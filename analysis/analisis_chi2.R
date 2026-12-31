# Análisis principal del artículo, en R (equivale a analysis/analisis_chi2.py).
#
# Entradas: data/conteos.csv, data/economia.csv
# Salidas : figures/resultados.tex (macros \res... y \resEn... con todas las cifras del texto)
#           figures/tabla_resultados.tex, figures/observado_vs_esperado.pdf, figures/residuos.pdf
# Uso     : Rscript analysis/analisis_chi2.R    (desde la raíz del repositorio)
# Solo usa R base (stats, grDevices, graphics): no hace falta instalar paquetes.

args_full <- commandArgs(trailingOnly = FALSE)
script <- sub("^--file=", "", args_full[grep("^--file=", args_full)])
RAIZ <- if (length(script)) normalizePath(file.path(dirname(script), "..")) else getwd()
FIG <- file.path(RAIZ, "figures")
dir.create(FIG, showWarnings = FALSE)
ALPHA <- 0.05

df <- read.csv(file.path(RAIZ, "data", "conteos.csv"), stringsAsFactors = FALSE)
cat_nom <- c("Cereza", "Manzana", "Naranja", "Coco", "Campana", "Sandía", "Estrella", "77", "BAR 50", "BAR 100", "Diamante")
ck  <- df$casillas_ck
fis <- df$observada_fisica
sim <- df$observada_simulador
stopifnot(sum(ck) == 24, sum(fis) == 240, sum(sim) == 240)

n    <- 240
E    <- n * ck / 24
k    <- length(ck)
gl   <- k - 1
crit <- qchisq(1 - ALPHA, gl)

num  <- function(x, d = 2) formatC(x, format = "f", digits = d)
pval <- function(p) if (p < 0.001) "p < 0.001" else paste("p =", num(p))
sgn  <- function(x) sprintf("%+.2f", x)

# ---------- Bondad de ajuste ----------
ajuste <- function(O) {
  pr <- chisq.test(O, p = ck / 24)               # H0: P(F_k) = c_k/24
  list(chi = unname(pr$statistic), p = pr$p.value, w = sqrt(unname(pr$statistic) / n), r = (O - E) / sqrt(E))
}
res_f <- ajuste(fis)
res_s <- ajuste(sim)

# ---------- Homogeneidad 2 x 11 ----------
tabla <- rbind(fis, sim)
hom   <- suppressWarnings(chisq.test(tabla, correct = FALSE))
Eh    <- hom$expected
V     <- sqrt(unname(hom$statistic) / (sum(tabla) * (min(dim(tabla)) - 1)))
gl_h  <- unname(hom$parameter)
crit_h <- qchisq(1 - ALPHA, gl_h)

# ---------- Potencia (Chi-cuadrado no central) ----------
pot <- sapply(c(0.1, 0.3, 0.5), function(w) 1 - pchisq(crit, gl, ncp = n * w^2))

# ---------- Bono del Diamante ----------
bono <- function(pref) {
  cols <- paste0(pref, "_", 1:3, "f")
  b <- colSums(df[, cols])
  bonos <- b[1] + b[2] / 2 + b[3] / 3
  frutas <- sum(b)
  perdidas <- sum(df[df$categoria == "Diamante_Giro_Extra", cols])
  c(bonos = unname(bonos), frutas = unname(frutas), perdidas = perdidas)
}
bF <- bono("bono_fisica")
bS <- bono("bono_simulador")

m <- list(
  Crit = num(crit, 3), GL = as.character(gl),
  ChiFis = num(res_f$chi), PFis = pval(res_f$p), WFis = num(res_f$w),
  ChiSim = num(res_s$chi), PSim = pval(res_s$p), WSim = num(res_s$w),
  ChiHom = num(unname(hom$statistic)), PHom = pval(hom$p.value), GLHom = as.character(gl_h),
  CritHom = num(crit_h, 3), VHom = num(V),
  EminHom = num(min(Eh), 1), NmenorCincoHom = as.character(sum(Eh < 5)), CeldasHom = as.character(length(Eh)),
  PotPeq = num(pot[1]), PotMed = num(pot[2]), PotGra = num(pot[3]),
  BonosFis = format(bF[["bonos"]]), FrutasFis = as.character(bF[["frutas"]]),
  MediaBonoFis = num(bF[["frutas"]] / bF[["bonos"]]), PerdidasFis = as.character(bF[["perdidas"]]),
  BonosSim = format(bS[["bonos"]]), FrutasSim = as.character(bS[["frutas"]]),
  MediaBonoSim = num(bS[["frutas"]] / bS[["bonos"]]), PerdidasSim = as.character(bS[["perdidas"]]),
  DiamFis = as.character(fis[k]), DiamSim = as.character(sim[k])
)

# ---------- Retorno de la apuesta fija a Cereza ----------
eco <- read.csv(file.path(RAIZ, "data", "economia.csv"))[1, ]
gasto <- eco$gasto_total_usd; perdida <- eco$perdida_neta_usd; costo <- eco$costo_por_giro_usd
stopifnot(abs(gasto - eco$giros * costo) < 1e-9)
devuelto <- gasto - perdida
cerezas_bono <- sum(df[df$categoria == "Cereza", c("bono_fisica_1f", "bono_fisica_2f", "bono_fisica_3f")])
rtp_dinero   <- devuelto / gasto
rtp_primaria <- fis[1] * 2 / n
rtp_conteo   <- (fis[1] + cerezas_bono) * 2 / n
rtp_teorico  <- 2 * ck[1] / 24
dif_usd <- (fis[1] + cerezas_bono) * 2 * costo - devuelto
m <- c(m, list(
  Gasto = num(gasto), Perdida = num(perdida), Devuelto = num(devuelto), CostoGiro = num(costo),
  RTPDinero = num(100 * rtp_dinero, 1), RTPConteo = num(100 * rtp_conteo, 1), RTPTeorico = num(100 * rtp_teorico, 1),
  RTPPrimaria = num(100 * rtp_primaria, 1), CerezasBono = as.character(cerezas_bono), DifUSD = num(dif_usd)
))
if (abs(dif_usd) > 0.005) message(sprintf("AVISO: los conteos predicen %+.2f USD respecto al dinero devuelto", dif_usd))

# ---------- Conteos y residuos por categoría ----------
CLAVE <- c("Cereza", "Manzana", "Naranja", "Coco", "Campana", "Sandia", "Estrella", "Siete", "BARa", "BARb", "Diam")
for (i in seq_along(CLAVE)) {
  m[[paste0("OFis", CLAVE[i])]] <- as.character(fis[i])
  m[[paste0("OSim", CLAVE[i])]] <- as.character(sim[i])
  m[[paste0("RFis", CLAVE[i])]] <- sgn(res_f$r[i])
  m[[paste0("RSim", CLAVE[i])]] <- sgn(res_s$r[i])
}

# ---------- Tabla II ----------
celda <- function(r) if (abs(r) > 2) sprintf("$\\mathbf{%s}$", sgn(r)) else sprintf("$%s$", sgn(r))
filas <- sprintf("%d & %s & %d & %.0f & %d & %s & %d & %s \\\\",
                 seq_len(k), cat_nom, ck, E, fis, sapply(res_f$r, celda), sim, sapply(res_s$r, celda))
writeLines(filas, file.path(FIG, "tabla_resultados.tex"), useBytes = TRUE)

# ---------- Macros (mismo formato que la versión en Python) ----------
lineas <- c("% Generado por analysis/analisis_chi2.R. No editar a mano.",
            sprintf("\\newcommand{\\res%s}{%s}", names(m), unlist(m)),
            "% Inglés (punto decimal)",
            sprintf("\\newcommand{\\resEn%s}{%s}", names(m), unlist(m)),
            "\\newcommand{\\resTablaFilas}{%", filas, "}")
con <- file(file.path(FIG, "resultados.tex"), open = "w", encoding = "UTF-8")
writeLines(lineas, con); close(con)

# ---------- Figuras ----------
colores <- c("#2b6cb0", "#ed8936")
figura <- function(archivo, cuerpo) {
  pdf(file.path(FIG, archivo), width = 3.5, height = 2.3, pointsize = 8, family = "serif")
  par(mar = c(5.2, 4, 0.6, 0.4), mgp = c(2.2, 0.6, 0))
  cuerpo()
  invisible(dev.off())
}
figura("observado_vs_esperado.pdf", function() {
  x <- barplot(rbind(fis, sim), beside = TRUE, col = colores, border = NA, names.arg = rep("", k),
               ylab = "Frecuencia", ylim = c(0, 80), las = 1)
  centros <- colMeans(x)
  segments(centros - 1, E, centros + 1, E, lwd = 1.5)
  text(centros, -3, cat_nom, srt = 55, adj = 1, xpd = TRUE)
  legend("topright", c("Máquina física", "Simulador", "Esperada"), fill = c(colores, NA), border = NA,
         lty = c(NA, NA, 1), bty = "n", cex = 0.9)
})
figura("residuos.pdf", function() {
  x <- barplot(rbind(res_f$r, res_s$r), beside = TRUE, col = colores, border = NA, names.arg = rep("", k),
               ylab = expression("Residuo " * (O[k] - E[k]) / sqrt(E[k])), ylim = c(-3.5, 3.5), las = 1)
  abline(h = c(-2, 2), lty = 2, col = "gray50"); abline(h = 0)
  text(colMeans(x), -3.9, cat_nom, srt = 55, adj = 1, xpd = TRUE)
  legend("bottomleft", c("Máquina física", "Simulador"), fill = colores, border = NA, bty = "n", cex = 0.9)
})

for (nm in names(m)) cat(sprintf("%-15s %s\n", nm, m[[nm]]))

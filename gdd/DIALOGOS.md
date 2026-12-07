# DIÁLOGOS — mapa generado desde Unity

> **Generado por `scripts/dialogos.py` (lo corre `validar.py`). NO editar a mano.**
> Se lee de las escenas de `ARG2026/Assets/ARG2026/Scenes` y de los ActionList asset.
> **Aparece cuando** = lo que tiene que ser cierto para que la opción esté en el menú (incluye lo que
>   hace falta para llegar a la conversación; las interacciones de hotspots se suponen siempre alcanzables).
> **Al elegirla** = variables, inventario y opciones que cambia (lo que pasa dentro de la opción).
> Los saberes de Cristian se registran en `gdd/saberes.json`.

## ⚠️ Avisos

- Diálogos: la variable `ServilletaPaso2` se consulta (assets/Examinar_servilleta) pero ninguna lista la activa
- Diálogos: la variable `ServilletaPaso3` se consulta (assets/Examinar_servilleta) pero ninguna lista la activa
- Diálogos: la variable `ServilletaPaso4` se consulta (assets/Examinar_servilleta) pero ninguna lista la activa
- Diálogos: la variable `ServilletaPaso5` se consulta (assets/Examinar_servilleta) pero ninguna lista la activa
- Diálogos: la variable `ServilletaPaso6` se consulta (assets/Examinar_servilleta) pero ninguna lista la activa

## CasaJimExterior

### Llamada: final

| # | Opción | Aparece cuando | Al elegirla |
|---|---|---|---|
| 1 | Le paso con Despacho. | NO tiene «Bidón con gasoil» y `LeyoRemito` y `NumeroDiscado = «492012»` y NO `NumeroDiscado = «»` y `VioQueElTelefonoLoDistrae` y NO `WipiEnTelefono` | `WipiEnTelefono` = sí |
| 2 | Mejor corto. | NO tiene «Bidón con gasoil» y `LeyoRemito` y `NumeroDiscado = «492012»` y NO `NumeroDiscado = «»` y `VioQueElTelefonoLoDistrae` y NO `WipiEnTelefono` | `LlamadaFallida` = sí |

### Llamada: quién

| # | Opción | Aparece cuando | Al elegirla |
|---|---|---|---|
| 1 | …PampaPetrol. | NO tiene «Bidón con gasoil» y `LeyoRemito` y `NumeroDiscado = «492012»` y NO `NumeroDiscado = «»` y `VioQueElTelefonoLoDistrae` y NO `WipiEnTelefono` (lo prende *Telefono publico: Usar*); se apaga en Telefono publico: Usar | — |
| 2 | …La Tosca. | NO tiene «Bidón con gasoil» y `NumeroDiscado = «492012»` y NO `NumeroDiscado = «»` y `VioQueElTelefonoLoDistrae` y NO `WipiEnTelefono` | — |
| 3 | …el intendente. | NO tiene «Bidón con gasoil» y `NumeroDiscado = «492012»` y NO `NumeroDiscado = «»` y `VioQueElTelefonoLoDistrae` y NO `WipiEnTelefono` | — |
| 4 | …Heather Brooks. | NO tiene «Bidón con gasoil» y `NumeroDiscado = «492012»` y NO `NumeroDiscado = «»` y `VioQueElTelefonoLoDistrae` y NO `WipiEnTelefono` | — |
| 5 | …su tía. | NO tiene «Bidón con gasoil» y `NumeroDiscado = «492012»` y NO `NumeroDiscado = «»` y `VioQueElTelefonoLoDistrae` y NO `WipiEnTelefono` | — |

### Llamada: reclamo

| # | Opción | Aparece cuando | Al elegirla |
|---|---|---|---|
| 1 | Cinco mil litros de nafta súper. | NO tiene «Bidón con gasoil» y `LeyoRemito` y `NumeroDiscado = «492012»` y NO `NumeroDiscado = «»` y `VioQueElTelefonoLoDistrae` y NO `WipiEnTelefono` | — |
| 2 | Dos mil litros de gasoil. Pedido 3421. | NO tiene «Bidón con gasoil» y `LeyoRemito` y `NumeroDiscado = «492012»` y NO `NumeroDiscado = «»` y `VioQueElTelefonoLoDistrae` y NO `WipiEnTelefono` (lo prende *Telefono publico: Usar*); se apaga en Telefono publico: Usar | — |
| 3 | Un camión lleno de hielo para el fernet. | NO tiene «Bidón con gasoil» y `LeyoRemito` y `NumeroDiscado = «492012»` y NO `NumeroDiscado = «»` y `VioQueElTelefonoLoDistrae` y NO `WipiEnTelefono` | — |
| 4 | Eh… se me traspapeló el remito. | NO tiene «Bidón con gasoil» y `LeyoRemito` y `NumeroDiscado = «492012»` y NO `NumeroDiscado = «»` y `VioQueElTelefonoLoDistrae` y NO `WipiEnTelefono` | — |

## CasaJimInterior

### Jim y Frames: charla

| # | Opción | Aparece cuando | Al elegirla |
|---|---|---|---|
| 1 | ¿Se acuerdan de La Babosa? | NO `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y NO `JimSaludado` y `NecesitaTransporte` · o · NO `JimPidioMoto` y `JimSaludado` y `NecesitaTransporte` · o · `BombaDeJimCambiada` y `JimPidioMoto` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimSaludado` y `NecesitaTransporte` y NO `SabeDelCombustibleAmbulancia` · o · `BombaDeJimCambiada` y NO `JimPidioMoto` y NO `JimSaludado` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimPidioMoto` y `JimSaludado` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimPidioCalza` y `JimSaludado` y `NecesitaTransporte` y `SabeDelCombustibleAmbulancia` · o · NO `BombaDeJimCambiada` y NO `JimPidioCalza` y `JimPidioMoto` y `NecesitaTransporte` y `SabeDelCombustibleAmbulancia` | — |
| 2 | ¿Eso de abajo de la pata es una bomba? | NO `BombaDeJimCambiada` y NO `JimVioBomba` y NO `SabeDelCombustibleAmbulancia` (lo prende *Jim y Frames: Hablar*); se apaga en Jim y Frames: Hablar, Opción Jim: la bomba | `JimVioBomba` = sí; apaga opción 2 *(si `JimVioBomba`)* |
| 3 | Jim, necesito esa bomba. | NO `BombaDeJimCambiada` y NO `JimPidioCalza` y `SabeDelCombustibleAmbulancia` (lo prende *Jim y Frames: Hablar*); se apaga en Jim y Frames: Hablar, Opción Jim: necesito la bomba | `JimPidioCalza` = sí; apaga opción 3 *(si `JimPidioCalza`)* |
| 4 | ¿Y el teléfono de la vereda? | NO `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y NO `JimSaludado` y `NecesitaTransporte` · o · NO `JimPidioMoto` y `JimSaludado` y `NecesitaTransporte` · o · `BombaDeJimCambiada` y `JimPidioMoto` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimSaludado` y `NecesitaTransporte` y NO `SabeDelCombustibleAmbulancia` · o · `BombaDeJimCambiada` y NO `JimPidioMoto` y NO `JimSaludado` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimPidioMoto` y `JimSaludado` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimPidioCalza` y `JimSaludado` y `NecesitaTransporte` y `SabeDelCombustibleAmbulancia` · o · NO `BombaDeJimCambiada` y NO `JimPidioCalza` y `JimPidioMoto` y `NecesitaTransporte` y `SabeDelCombustibleAmbulancia` | — |
| 5 | ¿Y esa moto? | NO `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y NO `JimSaludado` y `NecesitaTransporte` · o · NO `JimPidioMoto` y `JimSaludado` y `NecesitaTransporte` · o · `BombaDeJimCambiada` y `JimPidioMoto` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimSaludado` y `NecesitaTransporte` y NO `SabeDelCombustibleAmbulancia` · o · `BombaDeJimCambiada` y NO `JimPidioMoto` y NO `JimSaludado` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimPidioMoto` y `JimSaludado` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimPidioCalza` y `JimSaludado` y `NecesitaTransporte` y `SabeDelCombustibleAmbulancia` · o · NO `BombaDeJimCambiada` y NO `JimPidioCalza` y `JimPidioMoto` y `NecesitaTransporte` y `SabeDelCombustibleAmbulancia` | — |
| 7 | Jim, ¿me prestás la moto? | NO `JimPidioMoto` y `NecesitaTransporte` (lo prende *Jim y Frames: Hablar*); se apaga en Jim y Frames: Hablar, Opción Jim: prestame la moto | `JimPidioMoto` = sí; apaga opción 7 *(si `JimPidioMoto`)* |
| 8 | ¿Por qué tienen las mismas zapatillas? | NO `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y NO `JimSaludado` y `NecesitaTransporte` · o · NO `JimPidioMoto` y `JimSaludado` y `NecesitaTransporte` · o · `BombaDeJimCambiada` y `JimPidioMoto` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimSaludado` y `NecesitaTransporte` y NO `SabeDelCombustibleAmbulancia` · o · `BombaDeJimCambiada` y NO `JimPidioMoto` y NO `JimSaludado` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimPidioMoto` y `JimSaludado` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimPidioCalza` y `JimSaludado` y `NecesitaTransporte` y `SabeDelCombustibleAmbulancia` · o · NO `BombaDeJimCambiada` y NO `JimPidioCalza` y `JimPidioMoto` y `NecesitaTransporte` y `SabeDelCombustibleAmbulancia` | — |
| 6 | Me voy yendo. | NO `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y NO `JimSaludado` y `NecesitaTransporte` · o · NO `JimPidioMoto` y `JimSaludado` y `NecesitaTransporte` · o · `BombaDeJimCambiada` y `JimPidioMoto` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimSaludado` y `NecesitaTransporte` y NO `SabeDelCombustibleAmbulancia` · o · `BombaDeJimCambiada` y NO `JimPidioMoto` y NO `JimSaludado` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimPidioMoto` y `JimSaludado` y `NecesitaTransporte` · o · NO `BombaDeJimCambiada` y `JimPidioCalza` y `JimSaludado` y `NecesitaTransporte` y `SabeDelCombustibleAmbulancia` · o · NO `BombaDeJimCambiada` y NO `JimPidioCalza` y `JimPidioMoto` y `NecesitaTransporte` y `SabeDelCombustibleAmbulancia` | — |

## CasaPadresCristianFrente

### Bidón: ¿agarrarlo antes de tiempo?

| # | Opción | Aparece cuando | Al elegirla |
|---|---|---|---|
| 1 | Agarrarlo igual. Juego aventuras gráficas desde los noventa: todo sirve. | NO `PapaPrestoCamioncito` | + «Bidón»; `BidonAgarrado` = sí |
| 2 | Dejarlo ahí. No voy a entrar a ver a papá abrazado a un bidón vacío. | NO `PapaPrestoCamioncito` | — |

## CasaPadresCristianInterior

### Papá: charla

| # | Opción | Aparece cuando | Al elegirla |
|---|---|---|---|
| 0 | ¿Te acordás de un tango sobre una carrera de caballos? | `WipiContoTapera` (lo prende *Papá: Hablar*) | — |
| 2 | Pa, ¿me prestás la camioneta? | `NecesitaTransporte` y NO `PapaPrestoCamioncito` (lo prende *Papá: Hablar*); se apaga en Opción: camioneta, Papá: Hablar | `PapaPrestoCamioncito` = sí *(si `PapaRecuerda` y NO `PapaPrestoCamioncito`)*; apaga opción 2 *(si `PapaRecuerda` y `PapaPrestoCamioncito`)* |
| 3 | Pa, ¿me prestás el control remoto? | `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y `TeleApagada` · o · NO `PapaRecuerda` y `SabeControlConPilas` y NO `TeleApagada` y `WipiContoTapera` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y NO `WipiContoTapera` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y `TeleApagada` y `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` (lo prende *Papá: Hablar*); se apaga en Papá: Hablar | — |
| 4 | Vine a verte, pa. | NO `PapaRecuerda` y NO `TeleApagada` y `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaPrestoCamioncito` y NO `PapaRecuerda` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y NO `SabeControlConPilas` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y NO `WipiContoTapera` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y `TeleApagada` y `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y `SabeControlConPilas` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y `TeleApagada` y `WipiContoTapera` (de arranque; la apaga *Papá: Hablar*) | — |
| 5 | ¿Qué estás mirando, pa? | NO `PapaRecuerda` y NO `TeleApagada` y `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaPrestoCamioncito` y NO `PapaRecuerda` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y NO `SabeControlConPilas` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y NO `WipiContoTapera` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y `TeleApagada` y `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y `SabeControlConPilas` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y `TeleApagada` y `WipiContoTapera` (de arranque; la apaga *Papá: Hablar*) | — |
| 6 | ¿Y mamá? | `PapaRecuerda` · o · NO `PapaRecuerda` y NO `TeleApagada` y `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaPrestoCamioncito` y NO `PapaRecuerda` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y NO `SabeControlConPilas` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y NO `WipiContoTapera` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y `TeleApagada` y `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y `SabeControlConPilas` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y `TeleApagada` y `WipiContoTapera` | — |
| 1 | Nada, pa. Seguí mirando. | `PapaRecuerda` · o · NO `PapaRecuerda` y NO `TeleApagada` y `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaPrestoCamioncito` y NO `PapaRecuerda` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y NO `SabeControlConPilas` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y NO `WipiContoTapera` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y `TeleApagada` y `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y `SabeControlConPilas` y `TeleApagada` · o · NO `NecesitaTransporte` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaRecuerda` y `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y NO `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y NO `TeleApagada` y NO `WipiContoTapera` · o · `NecesitaTransporte` y `PapaPrestoCamioncito` y NO `PapaRecuerda` y NO `SabeControlConPilas` y `TeleApagada` y `WipiContoTapera` | — |

### Papá: ¿te quedás a escuchar?

| # | Opción | Aparece cuando | Al elegirla |
|---|---|---|---|
| 1 | Dale, pa. Un ratito. | `MP3 tema sonando contiene «tango»` y `PapaRecuerda` | — |
| 2 | Después, pa. Ando a las corridas con un trámite. | `MP3 tema sonando contiene «tango»` y `PapaRecuerda` | — |

### Wipi: charla

| # | Opción | Aparece cuando | Al elegirla |
|---|---|---|---|
| 1 | ¿Dónde dijiste que consigo instrumentos? | `WipiSaludado` | `LopezLecubeEnMapa` = sí *(si NO `LopezLecubeEnMapa`)*; `NecesitaTransporte` = sí *(si `LopezLecubeEnMapa`)*; `WipiContoTapera` = sí *(si `LopezLecubeEnMapa` y `NecesitaTransporte`)* |
| 2 | Después hablamos. | `WipiSaludado` | — |

## EstacionFelipeSola

### Chofer: charla

| # | Opción | Aparece cuando | Al elegirla |
|---|---|---|---|
| 1 | Necesito gasoil. | `ChoferSaludoEstacion` | `SabeDelCombustibleAmbulancia` = sí; prende opción 2 *(si `SabeDelCombustibleAmbulancia`)* |
| 2 | ¿No me vendés un poco del de la ambulancia? | `ChoferSaludoEstacion` y `SabeDelCombustibleAmbulancia` (lo prende *Chofer: Hablar, Opción chofer: Necesito gasoil.*) | — |
| 3 | ¿Para quién trabajás? | `ChoferSaludoEstacion` | — |
| 4 | ¿Y la ambulancia? | `ChoferSaludoEstacion` | — |
| 6 | ¿Dónde está la persona que atiende acá? | `ChoferSaludoEstacion` | — |
| 5 | Nada, gracias. | `ChoferSaludoEstacion` | — |

## Morgue

### Conversación: Chofer

| # | Opción | Aparece cuando | Al elegirla |
|---|---|---|---|
| 1 | ¿Con quién tengo el gusto? | siempre | — |
| 2 | Me parece que estoy perdido. | siempre | prende opción 3; prende opción 4; prende opción 5; prende opción 6 |
| 3 | ¿Y usted adónde va? | después de pasar por *Opción 2: Me parece que estoy perdido.* | — |
| 4 | ¿No me podría llevar? | después de pasar por *Opción 2: Me parece que estoy perdido.* | `ChoferPidioViaje` = sí *(si NO `ChoferPidioViaje`)* |
| 5 | ¿Cómo que no ve nunca a nadie? | después de pasar por *Opción 2: Me parece que estoy perdido.* | `ChoferExplicoSistema` = sí |
| 6 | ¿Por qué le dice fumón? | después de pasar por *Opción 2: Me parece que estoy perdido.* | — |
| 7 | ¿Usted escucha esta radio? | siempre | — |
| 8 | Bueno, lo dejo trabajar. | siempre | — |

## Variables globales

| id | Variable | La activan | La consultan | Saber |
|---|---|---|---|---|
| 0 | `InputRebindings` | — | — |  |
| 1 | `CajonTexto` | assets/Cajonera_Abrir | assets/Cajonera_Abrir |  |
| 2 | `CajonNumero` | assets/Cajonera_Abrir | assets/Cajonera_Abrir |  |
| 3 | `Cajon37Vaciado` | assets/Cajonera_Abrir, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_InicioFelipeSola, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | assets/Cajonera_Abrir |  |
| 4 | `Cajon12Vaciado` | assets/Cajonera_Abrir | assets/Cajonera_Abrir |  |
| 5 | `ChoferConocido` | assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_InicioFelipeSola, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil, assets/Intercomunicador_Hablar | assets/Intercomunicador_Hablar |  |
| 6 | `ChoferPidioViaje` | Morgue/Opción 4: ¿No me podría llevar?, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_InicioFelipeSola, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | Morgue/Opción 4: ¿No me podría llevar? |  |
| 7 | `ChoferExplicoSistema` | Morgue/Cutscene: OnStart, Morgue/Opción 5: ¿Cómo que no ve nunca a nadie?, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_InicioFelipeSola, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | — | El chofer le explicó el sistema de la camilla, la plataforma, la luz y el READY |
| 8 | `CamillaEnPlataforma` | Morgue/Camilla derecha: Arrastrar, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_InicioFelipeSola, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | Morgue/Camilla derecha: poner ficha 1, Morgue/Camilla derecha: poner ficha 2, Morgue/Cutscene: OnStart, assets/Intercomunicador_Ready |  |
| 9 | `⚠DEBUG_SaltearChofer` | — | Morgue/Cutscene: OnStart |  |
| 10 | `ChoferSeQuejoReady` | assets/Intercomunicador_Ready | assets/Intercomunicador_Ready |  |
| 11 | `FichaEnCamilla` | Morgue/Camilla derecha: poner ficha 1, Morgue/Camilla derecha: poner ficha 2 | Morgue/Camilla derecha: Arrastrar, Morgue/Camilla derecha: poner ficha 1, Morgue/Camilla derecha: poner ficha 2, assets/Intercomunicador_Ready |  |
| 12 | `CasaPadresReencuentroVisto` | CasaPadresCristianFrente/Puerta: Abrir, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianFrente/Puerta: Abrir |  |
| 13 | `MP3 Tangos` | assets/Combinar_pendrive_reproductor, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | assets/Combinar_pendrive_reproductor, assets/Examinar_reproductor |  |
| 14 | `MP3 carpeta sonando` | — | — |  |
| 15 | `PapaRecuerda` | CasaPadresCristianInterior/Papá escucha el parlante, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianInterior/Control: Agarrar, CasaPadresCristianInterior/Opción: camioneta, CasaPadresCristianInterior/Opción: tango de la carrera de caballos, CasaPadresCristianInterior/Papá: Hablar, CasaPadresCristianInterior/Papá: Mirar, CasaPadresCristianInterior/Parlante: suena un tema, assets/WipiHUD_Hablar, assets/WipiHUD_Hablar2 |  |
| 16 | `PendriveAgarrado` | CasaPadresCristianInterior/Cajón: Usar, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianInterior/Cajón: Usar, assets/WipiHUD_Hablar2 |  |
| 17 | `MP3 tema sonando` | — | CasaPadresCristianInterior/Papá escucha el parlante, CasaPadresCristianInterior/Parlante: suena un tema |  |
| 18 | `PapaPidioApagarTele` | CasaPadresCristianInterior/Parlante: suena un tema, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianInterior/Tele: Usar |  |
| 19 | `TeleApagada` | CasaPadresCristianInterior/Tele: Usar, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianInterior/Papá: Hablar, CasaPadresCristianInterior/Parlante: suena un tema, CasaPadresCristianInterior/Tele: Mirar, CasaPadresCristianInterior/Tele: Usar |  |
| 20 | `ParlantePapaHackeado` | CasaPadresCristianInterior/Parlante: suena un tema, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianInterior/Parlante: Mirar, CasaPadresCristianInterior/Parlante: Usar |  |
| 21 | `LoDeJimEnMapa` | assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil, assets/WipiHUD_Pista, assets/WipiHUD_PistaOtra, assets/Wipi_pista_Jim | CasaPadresCristianFrente/Ir al pueblo: abrir mapa, EstacionFelipeSola/Ir al pueblo: abrir mapa, EstacionFelipeSola/Tanque: Wipi y mapa |  |
| 22 | `WipiSaludado` | CasaPadresCristianInterior/Wipi: se da cuenta, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianInterior/Wipi: Hablar |  |
| 23 | `WipiContoTapera` | CasaPadresCristianInterior/Wipi: cuenta la tapera, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianInterior/Papá: Hablar, CasaPadresCristianInterior/Puerta de calle: Salir, CasaPadresCristianInterior/Wipi: Agarrar | Wipi le contó de La Tapera y del tango de la carrera de caballos que el papá recuerda (el gusto del papá por el tango en general no cuenta: Cristian lo sabe de siempre) |
| 24 | `SabeDelCombustibleAmbulancia` | EstacionFelipeSola/Opción chofer: Necesito gasoil., EstacionFelipeSola/Tanque: Mirar, EstacionFelipeSola/Tanque: Usar Bidón, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaJimInterior/Bomba: Agarrar, CasaJimInterior/Bomba: Examinar, CasaJimInterior/Bomba: Mirar, CasaJimInterior/Calza: poner la madera, CasaJimInterior/Jim y Frames: Hablar, EstacionFelipeSola/Chofer: Hablar, EstacionFelipeSola/Tanque: Usar, assets/WipiHUD_Hablar2 | En la estación no hay gasoil: PampaPetrol le debe dos mil litros al chofer, y la ambulancia tiene el tanque cargado |
| 25 | `JimSaludado` | CasaJimInterior/Jim y Frames: saludo, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaJimInterior/Cutscene: OnStart, CasaJimInterior/Jim y Frames: Hablar |  |
| 26 | `JimPidioCalza` | CasaJimInterior/Opción Jim: necesito la bomba, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaJimInterior/Jim y Frames: Hablar | La bomba calza la mesa del mate: para llevarla hay que dejar algo que calce (lo dice Jim al pedírsela, o Cristian al intentar agarrarla) |
| 27 | `BombaDeJimCambiada` | CasaJimInterior/Calza: poner la madera, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaJimInterior/Calza: tamaño justo, CasaJimInterior/Cutscene: OnStart, CasaJimInterior/Jim y Frames: Hablar, assets/WipiHUD_Hablar, assets/WipiHUD_Hablar2, assets/Wipi_pista_Jim |  |
| 28 | `BidonAgarrado` | CasaPadresCristianFrente/Bidón: Agarrar, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianFrente/Cutscene: OnStart, CasaPadresCristianFrente/Mapa: quedarse en casa, CasaPadresCristianInterior/Opción: camioneta |  |
| 29 | `LopezLecubeEnMapa` | CasaPadresCristianInterior/Wipi: cuenta la tapera, IglesiaLopezLecubeExterior/Cutscene: OnStart, IglesiaLopezLecubeInterior/Cutscene: OnStart, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianInterior/Wipi: cuenta la tapera, assets/Examinar_mapa_grande | Wipi le dijo que La Tapera queda en López Lecube, cerca de la iglesia |
| 30 | `NecesitaTransporte` | CasaPadresCristianInterior/Wipi: cuenta la tapera, IglesiaLopezLecubeExterior/Cutscene: OnStart, IglesiaLopezLecubeInterior/Cutscene: OnStart, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil, assets/MapaGrande_LopezLecube | CasaJimInterior/Jim y Frames: Hablar, CasaPadresCristianInterior/Papá: Hablar, assets/WipiHUD_Hablar, assets/WipiHUD_Hablar2 |  |
| 31 | `PapaPrestoCamioncito` | CasaPadresCristianInterior/Opción: camioneta, IglesiaLopezLecubeExterior/Cutscene: OnStart, IglesiaLopezLecubeInterior/Cutscene: OnStart, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianFrente/Bidón: Agarrar, CasaPadresCristianFrente/Camioneta: Usar, CasaPadresCristianInterior/Opción: camioneta, CasaPadresCristianInterior/Papá: Hablar, EstacionFelipeSola/Cutscene: OnStart, EstacionFelipeSola/Mapa: quedarse en la estacion, EstacionFelipeSola/Puerta oficina: Usar, EstacionFelipeSola/Remito: Examinar, EstacionFelipeSola/Surtidores: Mirar, EstacionFelipeSola/Surtidores: Usar, EstacionFelipeSola/Surtidores: Usar Bidón, EstacionFelipeSola/Tanque: Mirar, EstacionFelipeSola/Tanque: Usar Bidón, EstacionFelipeSola/Ventana: Examinar, assets/MapaGrande_LopezLecube, assets/WipiHUD_Hablar, assets/WipiHUD_Hablar2 |  |
| 32 | `LeyoRemito` | EstacionFelipeSola/Remito: Examinar, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaJimExterior/Llamada: corta, CasaJimExterior/Telefono publico: Usar, assets/WipiHUD_Hablar2 |  |
| 33 | `NumeroEstacion` | EstacionFelipeSola/Remito: Examinar, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | assets/WipiHUD_Hablar2 | Leyó el remito: pedido 3421 y teléfono de la estación 492012 |
| 34 | `WipiEnTelefono` | CasaJimExterior/Llamada final: Le paso con Despacho., CasaJimExterior/Wipi teléfono: Agarrar, assets/Debug_Hito_SacarGasoil | CasaJimExterior/Cutscene: OnStart, CasaJimExterior/Mapa: quedarse en lo de Jim, CasaJimExterior/Telefono publico: Usar, CasaPadresCristianFrente/Camioneta: Usar, EstacionFelipeSola/Cutscene: OnStart, EstacionFelipeSola/Mapa: quedarse en la estacion, EstacionFelipeSola/Puerta oficina: Usar, EstacionFelipeSola/Remito: Agarrar, EstacionFelipeSola/Remito: Examinar, EstacionFelipeSola/Surtidores: Mirar, EstacionFelipeSola/Surtidores: Usar, EstacionFelipeSola/Surtidores: Usar Bidón, EstacionFelipeSola/Tanque: Mirar, EstacionFelipeSola/Tanque: Usar, EstacionFelipeSola/Tanque: Usar Bidón, EstacionFelipeSola/Tanque: Usar Bidón con bomba, EstacionFelipeSola/Telefono: temporizador, EstacionFelipeSola/Ventana: Examinar |  |
| 35 | `CamionetaConGasoil` | CasaPadresCristianFrente/Camioneta: Usar Bidón lleno, IglesiaLopezLecubeExterior/Cutscene: OnStart, IglesiaLopezLecubeInterior/Cutscene: OnStart, assets/Debug_Hito_LopezLecube | CasaJimExterior/Wipi teléfono: Agarrar, CasaPadresCristianFrente/Camioneta: Usar, assets/Examinar_mapa_grande, assets/WipiHUD_Hablar2 |  |
| 36 | `LlamadaFallida` | CasaJimExterior/Llamada final: Mejor corto. | assets/WipiHUD_Hablar2 |  |
| 37 | `WipiMandoALoDeJim` | assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil, assets/WipiHUD_Pista, assets/WipiHUD_PistaOtra, assets/Wipi_pista_Jim | assets/Wipi_pista_Jim | Wipi le dijo que Jim vive comprando porquerías por internet y que lo visite para conseguir algo que pase el gasoil (WipiHUD_Pista al preguntarle «¿Qué hago ahora?» después de saber lo del tanque de la ambulancia) |
| 38 | `VioQueElTelefonoLoDistrae` | EstacionFelipeSola/Telefono: suena, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaJimExterior/Telefono publico: Usar, EstacionFelipeSola/Remito: Examinar, EstacionFelipeSola/Tanque: Mirar, EstacionFelipeSola/Tanque: Usar Bidón, EstacionFelipeSola/Telefono: suena | Cuando suena el teléfono del kiosco, el chofer larga todo y entra a atender: llamándolo se lo puede sacar de al lado de la ambulancia (Telefono: suena, la primera vez) |
| 39 | `NumeroDiscado` | CasaJimExterior/Telefono publico: Usar, assets/Telefono_Colgar, assets/Telefono_Llamar, assets/Telefono_Tecla_0, assets/Telefono_Tecla_1, assets/Telefono_Tecla_2, assets/Telefono_Tecla_3, assets/Telefono_Tecla_4, assets/Telefono_Tecla_5, assets/Telefono_Tecla_6, assets/Telefono_Tecla_7, assets/Telefono_Tecla_8, assets/Telefono_Tecla_9, assets/Telefono_Tecla_asterisco, assets/Telefono_Tecla_numeral | CasaJimExterior/Telefono publico: Usar, assets/Telefono_Dial |  |
| 40 | `SabeControlConPilas` | CasaPadresCristianInterior/Control: Examinar, CasaPadresCristianInterior/Control: Mirar, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | CasaPadresCristianInterior/Papá: Hablar | Cristian miró el control de papá y vio que anda con dos pilas AA (living de la casa de los padres) |
| 41 | `ServilletaLeida` | assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_InicioFelipeSola, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil, assets/Examinar_servilleta | assets/Examinar_servilleta |  |
| 42 | `ServilletaPaso1` | CasaPadresCristianInterior/Wipi: se da cuenta, assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | assets/Examinar_servilleta |  |
| 43 | `ServilletaPaso2` | — | assets/Examinar_servilleta |  |
| 44 | `ServilletaPaso3` | — | assets/Examinar_servilleta |  |
| 45 | `ServilletaPaso4` | — | assets/Examinar_servilleta |  |
| 46 | `ServilletaPaso5` | — | assets/Examinar_servilleta |  |
| 47 | `ServilletaPaso6` | — | assets/Examinar_servilleta |  |
| 48 | `EnFelipeSola` | assets/Debug_Hito_BuscarGasoil, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_InicioFelipeSola, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil, assets/Inventario_reponer | assets/Examinar_mapa_grande |  |
| 49 | `ChoferSaludoEstacion` | EstacionFelipeSola/Chofer: Hablar, assets/Debug_Hito_DistraerChoferEstacion, assets/Debug_Hito_LopezLecube, assets/Debug_Hito_SacarGasoil | EstacionFelipeSola/Chofer: Hablar |  |
| 50 | `JimVioBomba` | CasaJimInterior/Opción Jim: la bomba | CasaJimInterior/Jim y Frames: Hablar |  |
| 51 | `JimPidioMoto` | CasaJimInterior/Opción Jim: prestame la moto | CasaJimInterior/Jim y Frames: Hablar |  |
| 52 | `WipiPistaTema` | assets/WipiHUD_Hablar2 | assets/WipiHUD_Hablar2, assets/WipiHUD_Pista, assets/WipiHUD_PistaOtra |  |
| 53 | `WipiPistaNivel` | assets/WipiHUD_Hablar2, assets/WipiHUD_Pista, assets/WipiHUD_PistaOtra | assets/WipiHUD_Hablar2 |  |
| 54 | `DigitosDiscados` | CasaJimExterior/Telefono publico: Usar, assets/Telefono_Tecla_0, assets/Telefono_Tecla_1, assets/Telefono_Tecla_2, assets/Telefono_Tecla_3, assets/Telefono_Tecla_4, assets/Telefono_Tecla_5, assets/Telefono_Tecla_6, assets/Telefono_Tecla_7, assets/Telefono_Tecla_8, assets/Telefono_Tecla_9, assets/Telefono_Tecla_asterisco, assets/Telefono_Tecla_numeral | assets/Telefono_Tecla_0, assets/Telefono_Tecla_1, assets/Telefono_Tecla_2, assets/Telefono_Tecla_3, assets/Telefono_Tecla_4, assets/Telefono_Tecla_5, assets/Telefono_Tecla_6, assets/Telefono_Tecla_7, assets/Telefono_Tecla_8, assets/Telefono_Tecla_9, assets/Telefono_Tecla_asterisco, assets/Telefono_Tecla_numeral |  |
| 55 | `MapaMarcoLoDeJim` | CasaPadresCristianFrente/Ir al pueblo: abrir mapa, EstacionFelipeSola/Ir al pueblo: abrir mapa, EstacionFelipeSola/Tanque: Wipi y mapa, assets/Debug_Hito_LopezLecube | CasaPadresCristianFrente/Ir al pueblo: abrir mapa, EstacionFelipeSola/Ir al pueblo: abrir mapa |  |
| 56 | `MapaMarcoLopezLecube` | assets/Debug_Hito_LopezLecube, assets/Examinar_mapa_grande, assets/MapaGrande_mostrar_LopezLecube | assets/Examinar_mapa_grande |  |
| 57 | `MapaMarcoTapera` | assets/Debug_Hito_LopezLecube, assets/Examinar_mapa_grande | assets/Examinar_mapa_grande |  |
| 58 | `EnLopezLecube` | CasaPadresCristianFrente/Camioneta: Usar, IglesiaLopezLecubeExterior/Cutscene: OnStart, IglesiaLopezLecubeInterior/Cutscene: OnStart, assets/Debug_Hito_LopezLecube, assets/Inventario_reponer, assets/MapaGrande_FelipeSola | assets/Examinar_mapa_grande, assets/MapaGrande_FelipeSola, assets/MapaGrande_LopezLecube |  |
| 59 | `WipiSaludoN` | — | — |  |
| 60 | `SonidoRueda` | — | — |  |
| 61 | `VolumenRueda` | — | — |  |
| 62 | `TamanoRueda` | — | — |  |

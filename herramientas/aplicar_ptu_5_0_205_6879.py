#!/usr/bin/env python3
"""Integra las 195 cadenas nuevas de PTU 5.0.205.6879."""

from collections import defaultdict
from pathlib import Path
import sys

T = {
"BP_MISSIONREWARD_NYX_Missionboard_01":"Cargador para pistola Salvo Frag",
"BP_MISSIONREWARD_NYX_Missionboard_02":"Cargador para pistola LH86",
"BP_MISSIONREWARD_NYX_Missionboard_03":"Batería para Demeco LMG",
"BP_MISSIONREWARD_NYX_Missionboard_04":"Cargador para P4-AR",
"BP_MISSIONREWARD_NYX_Missionboard_07":"Mira para arma",
"BP_MISSIONREWARD_NYX_Missionboard_09":"Pieza de armadura Morozov-SH Snowdrift",
"BP_MISSIONREWARD_NYX_Missionboard_10":"Accesorio para arma",
"BP_MISSIONREWARD_NYX_Missionboard_11":"Mira para arma",
"BP_MISSIONREWARD_NYX_Missionboard_12":"Accesorio para arma",
"BP_MISSIONREWARD_NYX_Missionboard_15":"Escopeta Devastator «Desert Shadow»",
"BP_MISSIONREWARD_NYX_Missionboard_17":"Accesorio de minería Waveshift",
"BP_MISSIONREWARD_NYX_Missionboard_18":"Accesorio de minería BoreMax",
"BP_MISSIONREWARD_NYX_Missionboard_19":"Accesorio de minería Okunis",
"BP_MISSIONREWARD_NYX_Missionboard_20":"Accesorio de minería Stalwart",
"BP_MISSIONREWARD_NYX_Missionboard_21":"Accesorio de minería Sabir",
"BP_MISSIONREWARD_NYX_Missionboard_22":"Accesorio de minería OptiMax",
"BP_MISSIONREWARD_NYX_Missionboard_25":"Pieza de armadura roja y plateada",
"BP_MISSIONREWARD_NYX_Missionboard_26":"Pieza de armadura roja y plateada",
"BP_MISSIONREWARD_NYX_Missionboard_27":"Accesorio para arma",
"BP_MISSIONREWARD_NYX_Missionboard_28":"Mira FarSight",
"BP_MISSIONREWARD_NYX_Missionboard_29":"Mira Delta LL",
"BP_MISSIONREWARD_NYX_Missionboard_31":"Pecho ORC-mkV rojo",
"BP_MISSIONREWARD_NYX_Missionboard_34":"Mira Omarof",
"BP_MISSIONREWARD_NYX_Missionboard_35":"Accesorio para arma",
"BP_MISSIONREWARD_NYX_Missionboard_36":"Variante de pistola Hellion o munición",
"BP_MISSIONREWARD_NYX_Missionboard_37":"Variante de rifle Model-K2 o munición",
"BP_MISSIONREWARD_NYX_Missionboard_38":"Variante de ametralladora ligera Verdict o munición",
"BP_MISSIONREWARD_NYX_Missionboard_39":"Pieza de armadura o arma",
"FreightElevator_Degraded":"Degradado",
"FreightElevator_Stolen":"Robado",
"Hockrow_RecoverItem_Teachs_Desc_001":r"Agencia Hockrow \nExpediente n.º RO4E57ES\nInvestigador principal: Arken Mallor\n\nResumen del caso: \nEl mecánico jefe de Teach's Ship Shop, hermano del propietario Clarence Cleever, tuvo que despedir a un mecánico hace unas semanas, y el exempleado descontento se llevó su <EM4>juego de herramientas personalizado</EM4>. Lo ha tenido durante décadas y está deseando recuperarlo. Por eso ha ofrecido un incentivo adicional para acelerar su recuperación: un <EM4>MISC PELICAN</EM4>. Parece que el comprador original no se presentó, así que su pérdida es tu ganancia.\n\nAcciones del investigador contratado:\nDirígete a <EM4>~mission(Location|Address)</EM4>, recupera el <EM4>juego de herramientas desaparecido</EM4> y devuélvelo a <EM4>un casillero de entrega de Teach's Ship Shop</EM4>.\n\nNotas adicionales:\nNo está claro con qué hostilidades podrías encontrarte durante la investigación, así que dejo en tus manos garantizar tu propia seguridad.",
"Hockrow_RecoverItem_Teachs_Obj_Long_001":"Entrega ~mission(Item) en una taquilla de entregas de Teach's Ship Shop en Levski.",
"Hockrow_RecoverItem_Teachs_Obj_Short_001":"Entrega ~mission(Item) en Teach's",
"Hockrow_RecoverItem_Teachs_Title_001":"Herramientas robadas de Teach's",
"Item_Desc_Carryable_2H_FL_Container_anim_socket_Set_Static":"Este juego de herramientas pertenece a Clarence Cleever. Si lo encuentras, devuélvelo a Teach's Ship Shop en Levski.",
"Item_Name_Carryable_2H_FL_Container_anim_socket_Set_Static":"Juego de herramientas de Cleever",
"crafting_machine_ItemFabricator_Vehicle_ANVL_Auxilia":"Fabricador de objetos RediMake «HM6»",
"crafting_machine_ItemFabricator_Vehicle_ANVL_Auxilia_desc":r"Fabricante: KE Group\nTipo de objeto: Fabricador de objetos\n \nEste fabricador de objetos estándar de la industria fue el primero en utilizar el sistema de planos, hoy generalizado, que permitía a sus propietarios crear duplicados de productos de marca desde la comodidad de su hogar. Esta edición se creó junto con Anvil para la serie HM6 y se ha modificado para cumplir sus requisitos.",
"crafting_machine_ItemFabricator_Vehicle_Grin_MFC":"Fabricador de objetos RediMake «MXC»",
"crafting_machine_ItemFabricator_Vehicle_Grin_MFC_desc":r"Fabricante: KE Group\nTipo de objeto: Fabricador de objetos\n \nEste fabricador de objetos estándar de la industria fue el primero en utilizar el sistema de planos, hoy generalizado, que permitía a sus propietarios crear duplicados de productos de marca desde la comodidad de su hogar. Esta edición se creó junto con Greycat para la serie MXC y se ha modificado para cumplir sus requisitos.",
"crafting_machine_fabricator_auxilia_bonus":"Reduce un 30 % el tiempo de fabricación de armaduras personales.",
"crafting_machine_fabricator_mfc_bonus":"Reduce un 30 % el tiempo de fabricación de armas personales.",
"ea_ui_cm_RespawnsReplenished":"%dx REAPARICIONES AÑADIDAS",
"ea_ui_spawning_loadout_CustomNoNumber":"Personalizado",
"item_DescARGO_MPUV_Module_1C_CargoPod":"Auténtico estibador intergaláctico, un enorme número de Argo MPUV equipados con el módulo de carga 1C se encarga de cargar y descargar mercancías en naves que no pueden aterrizar en planetas ni entrar en diques secos.",
"item_DescARGO_MPUV_Module_1P_PassengerPod":"El módulo de pasajeros 1P del Argo MPUV está destinado a una responsabilidad sencilla pero increíblemente importante: trasladar grupos de personas de un lugar a otro.",
"item_DescARGO_MPUV_Module_1T_CargoGrid":"El módulo 1T del Argo MPUV está equipado para mover con facilidad contenedores hacia y desde su rejilla de carga mediante un rayo tractor, lo que lo convierte en un vehículo de apoyo ideal en zonas de aterrizaje y estaciones espaciales.",
"item_DescAtlas_Paint_Black_Green_Brown":"La pintura Arbor Camo combina funcionalidad y presencia con un patrón de camuflaje verde, negro y marrón rojizo.",
"item_DescAtlas_Paint_Black_Red_White":"Destaca con la pintura Firefront, que luce un llamativo rojo sobre una base negra con pinceladas blancas.",
"item_DescAtlas_Paint_Grey":"La pintura Stonefall decora su estilizado blindaje gris claro con discretos detalles amarillo arena.",
"item_DescAtlas_Paint_Metal":"Afronta con audacia cualquier desafío con la pintura Jade Storm, de blindaje gris y vivos detalles verde azulado.",
"item_DescMTC_Paint_blue_grey_red":"Dale a tu vehículo de la serie MXC un aspecto profesional listo para el frente con la pintura Steelheart, que presenta camuflaje gris y ribetes rojo oscuro.",
"item_DescMTC_Paint_gold_grey_grey":"La pintura Goldstrike, que nunca se conforma con menos que lo mejor, engalana tu vehículo de la serie MXC con oro reluciente y detalles gris oscuro.",
"item_DescMTC_Paint_green_brown_green":"Equipada con camuflaje digital verde y marrón, la pintura Backwoods está lista para acompañar a tu vehículo de la serie MXC hasta el final de cualquier operación.",
"item_DescMTC_Paint_green_green_yellow":"Con su verde intenso y detalles amarillo vara de oro, la pintura Purslane hará notar la presencia de tu vehículo de la serie MXC sin que destaque demasiado.",
"item_Desc_srvl_jacket_01_01_04":r"Capacidad de carga: 1K µSCU\n\nConfeccionada con tela vieja, armadura recuperada y piezas de naves abandonadas, esta práctica chaqueta se sujeta al usuario mediante resistentes correas de cuero.",
"item_Desc_srvl_jacket_01_01_16":r"Capacidad de carga: 1K µSCU\n\nConfeccionada con tela vieja, armadura recuperada y piezas de naves abandonadas, esta práctica chaqueta se sujeta al usuario mediante resistentes correas de cuero.",
"item_Desc_srvl_jacket_01_01_18":r"Capacidad de carga: 1K µSCU\n\nConfeccionada con tela vieja, armadura recuperada y piezas de naves abandonadas, esta práctica chaqueta se sujeta al usuario mediante resistentes correas de cuero.",
"item_Desc_srvl_jacket_01_01_19":r"Capacidad de carga: 1K µSCU\n\nConfeccionada con tela vieja, armadura recuperada y piezas de naves abandonadas, esta práctica chaqueta se sujeta al usuario mediante resistentes correas de cuero.",
"item_NameARGO_MPUV_Module_1C_CargoPod":"Módulo MPUV-1C", "item_NameARGO_MPUV_Module_1P_PassengerPod":"Módulo MPUV-1P", "item_NameARGO_MPUV_Module_1T_CargoGrid":"Módulo MPUV-1T",
"item_NameAtlas_Paint_Black_Green_Brown":"Pintura HM6 Arbor Camo", "item_NameAtlas_Paint_Black_Red_White":"Pintura HM6 Firefront", "item_NameAtlas_Paint_Grey":"Pintura HM6 Stonefall", "item_NameAtlas_Paint_Metal":"Pintura HM6 Jade Storm",
"item_NameMTC_Paint_blue_grey_red":"Pintura MXC Steelheart", "item_NameMTC_Paint_gold_grey_grey":"Pintura MXC Goldstrike", "item_NameMTC_Paint_green_brown_green":"Pintura MXC Backwoods Camo", "item_NameMTC_Paint_green_green_yellow":"Pintura MXC Purslane",
"item_Name_Turret_Automated_TALN_AA_Ground_Missiles_Destructible_SecurityNetwork_Super":"Torreta MTX-AA",
"mfd_config_group0":"Añadir al grupo 0",
"pause_OptionsGameTelemetryPassphrase":"Contraseña de telemetría del juego",
"pause_OptionsGameTelemetryPassphraseDesc":"Las aplicaciones deben enviar esta contraseña para conectarse. Selecciónala para copiarla al portapapeles y pégala después en la aplicación.",
"pause_OptionsGameTelemetryRegeneratePassphrase":"Nueva contraseña de telemetría del juego", "pause_OptionsGameTelemetryRegeneratePassphraseButton":"Regenerar",
"pause_OptionsGameTelemetryRegeneratePassphraseDesc":"Genera una nueva contraseña aleatoria. Las aplicaciones conectadas se desconectarán y necesitarán la nueva contraseña para volver a conectarse.",
"ui_MFD_Weapon_Group":"GRP", "ui_MFD_Weapon_Group_0":"GRP 0", "ui_interactor_start_brushes":"Iniciar cepillos", "ui_interactor_stop_brushes":"Detener cepillos",
"ui_pit_inventory_deletebrickeditem":"Eliminar objeto inutilizable", "ui_pit_inventory_deletebrickeditems":"Eliminar objetos inutilizables",
"vehicle_DescANVL_Auxilia":r"Fabricante: Anvil Aerospace\nEspecialidad: Generalista\n\nEl Auxilia, miembro polivalente de la robusta serie HM6, incorpora instalaciones médicas y de fabricación junto con las capacidades de combate por las que Anvil es conocida. En conjunto, el Auxilia garantiza que tendrás todo lo necesario en un vehículo terrestre dentro de un único paquete fuertemente blindado.",
"vehicle_DescARGO_MPUV_Base":r"Fabricante: Argo Astronautics \nEspecialidad: Modular \n\nLa plataforma Argo MPUV consta de una cabina universal a la que pueden acoplarse distintos módulos especializados. Fácil de pilotar, la versatilidad y el pequeño tamaño de este vehículo utilitario multipropósito lo han convertido en una imagen habitual en los muelles espaciales del Imperio, donde traslada sin descanso personas, carga y mucho más hasta su siguiente destino.",
"vehicle_DescGrin_MFC":r"Fabricante: Greycat Industrial\nEspecialidad: Fabricación\n \nNada impide tanto que un negocio despegue como no tener el equipo adecuado en el lugar y el momento precisos. Para aliviar estos problemas de suministro, causantes del fracaso de muchas empresas emergentes, los ingenieros de Greycat han creado el Centro de Fabricación Móvil MFC. Con un resistente chasis todoterreno y un fabricador avanzado capaz de fabricar y reparar una amplia variedad de objetos, el MFC lleva tu cadena de suministro donde más la necesitas.",
"vehicle_DescMISC_Raptor":r"Fabricante: MISC\nEspecialidad: Limpieza\n\nEs una galaxia sucia, pero el MISC RAPTOR (Reclamation and Personal Transportation of Rubbish) es tu arma definitiva en la guerra contra la basura. Equipado de fábrica con cepillos industriales de alta resistencia para afrontar los mayores desastres con precisión y confianza, el RAPTOR lleva todo lo necesario para tu cruzada de limpieza. Desde su cómoda cabina reductora de olores hasta el gran depósito de residuos, descubre por qué el RAPTOR es el vehículo de limpieza elegido por los héroes dispuestos a ensuciarse las manos.",
"vehicle_DescMISC_Raptor_Base_Module":"Este contenedor está diseñado para guardar la basura y los residuos recogidos por el MISC RAPTOR.",
"vehicle_DescMISC_Raptor_Cargo":r"Fabricante: MISC\nEspecialidad: Carga ligera\n\nSi existe una verdad universal al gestionar equipo y suministros, es que nunca parecen estar donde hacen falta. Por eso MISC creó el PELICAN (Personal Equipment Loader Including Cargo and Necessities). Con una resistente plataforma de carga capaz de soportar los baches del camino, el PELICAN es el camión elegido por el Imperio para el transporte y la gestión logística local de mercancías.\n",
"vehicle_DescMISC_Raptor_Cargo_Module":"Esta plataforma de carga puede instalarse en la parte trasera del MISC PELICAN y del MISC RAPTOR para transportar equipo y entregar cargamentos.",
"vehicle_NameANVL_Auxilia":"Anvil HM6 Auxilia", "vehicle_NameANVL_Auxilia_short":"Auxilia", "vehicle_NameARGO_MPUV_Base":"Argo MPUV", "vehicle_NameGrin_MFC":"Greycat MFC", "vehicle_NameGrin_MFC_short":"MFC", "vehicle_NameMISC_Raptor":"MISC RAPTOR", "vehicle_NameMISC_Raptor_Base_Module":"Contenedor de residuos RAPTOR", "vehicle_NameMISC_Raptor_Cargo":"MISC PELICAN", "vehicle_NameMISC_Raptor_Cargo_Module":"Plataforma de carga PELICAN", "vehicle_NameMISC_Raptor_Cargo_Short":"PELICAN", "vehicle_NameMISC_Raptor_Short":"RAPTOR",
}

# Ajustes de terminología coherentes con el resto del catálogo.
T["Hockrow_RecoverItem_Teachs_Desc_001"] = T["Hockrow_RecoverItem_Teachs_Desc_001"].replace(
    "un casillero de entrega", "una taquilla de entregas"
)
for _key in (
    "vehicle_DescANVL_Auxilia",
    "vehicle_DescARGO_MPUV_Base",
    "vehicle_DescGrin_MFC",
    "vehicle_DescMISC_Raptor",
    "vehicle_DescMISC_Raptor_Cargo",
):
    T[_key] = T[_key].replace("Especialidad:", "Enfoque:")

def load(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines(); values = {}; rawkeys = {}
    for line in lines:
        if "=" in line:
            raw, value = line.split("=", 1); key = raw.removesuffix(",P")
            values[key] = value; rawkeys[key] = raw
    return lines, values, rawkeys

def main():
    if len(sys.argv) != 3: raise SystemExit("Uso: python herramientas/aplicar_ptu_5_0_205_6879.py GLOBAL_ES GLOBAL_EN")
    es_path, en_path = map(Path, sys.argv[1:]); lines, es, _ = load(es_path); _, en, raw_en = load(en_path)
    missing = [k for k in en if k not in es]
    reverse = defaultdict(list)
    for key, value in en.items():
        if key in es: reverse[value].append(es[key])
    additions = {}
    for key in missing:
        if key in T: additions[key] = T[key]; continue
        candidates = set(reverse[en[key]])
        if len(candidates) != 1: raise SystemExit(f"Sin traducción inequívoca: {key} ({len(candidates)} variantes)")
        additions[key] = candidates.pop().rstrip()
    if len(missing) != 195: raise SystemExit(f"Se esperaban 195 claves nuevas y hay {len(missing)}")
    for key in missing: lines.append(f"{raw_en[key]}={additions[key]}")
    raw = es_path.read_bytes(); nl = "\r\n" if b"\r\n" in raw else "\n"; bom = b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b""
    es_path.write_bytes(bom + (nl.join(lines) + nl).encode("utf-8"))
    print(f"Añadidas {len(additions)} claves de PTU 5.0.205.6879 ({len(T)} manuales y {len(additions)-len(T)} reutilizadas).")
if __name__ == "__main__": main()

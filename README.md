# IOT pokus

## Popis
Tento repozitář je příkladem použití WIO Terminalu jako vstupně-výstupní iot zařízení komunikujícího přes WiFi s SSR dashbordem.

## Architektura a způsob komunikace
- Na WIO terminalu běží rest api, které má na routě "/" definici svých schopností ve formátu JSON.
```json
{"get":[{"route":"light","text":"Light level"},{"route":"color","text":"Current color"}],"set":[{"route":"color","dataType":"uint16","text":"Set color"}]}
```
- dále "/get/*" roty pro aktuální stav zařízení (jas a aktuální barva displeje) a obdobné set routy pro změny (barvy obrazovky)
- Jednoduchá Flask aplikace umožňuje uložit IP adresy (zobrazí se vždy po startu nebo později při stisku tlačítka A na WIO terminálu) a ovládat daná zařízení na základě jejich dovedností (UI se sestavuje na základě definičního JSONu na serveru a se změnou definice schopností senzoru se při příštím načtění aktulizuje web ui)

## Spuštění projektu
### Závyslosti
- Musíte mít připravé Arduino IDE s již nastavenou podporou pro [WIO terminal](https://wiki.seeedstudio.com/Wio-Terminal-Getting-Started/), [Python3](https://www.python.org/downloads/) a [UV](https://docs.astral.sh/uv/getting-started/installation/)

### Samotné spuštění
1. V rootu repozitáře vytvořte soubor ssid.h s přihlašovacími údaji k WiFi
```cpp
const char *ssid = "";
const char *password = "";
```
2. Zkompilujte a nahrajte tento sketch do WIO terminálu
3. Ve složce backend zinicializujte uv
```bash
uv init
```
4. Spuštete server 
```bash
uv run main.py
```
5. V prohlížeči přistupte na v terminálu zobrazenou adresu

## Demonstrace projektu 
Po zapnutí a světelný senzor zakryt
![Po zapnutí a světelný senzor zakryt](./imgs/boot_up.jpg)
Naměřená nízká intenzita světla
![Naměřená nízká intenzita světla](./imgs/low_light.jpg)
Světelný senzor odekryt
![Světelný senzor odekryt](./imgs/uncover_light_sensor.png)
Naměřená vyšší světelná intenzita
![Naměřená vyšší světelná intenzita](./imgs/high_light.png)
Změna barvy z web ui
![Změna barvy z web ui](./imgs/change_color.png)
Projev změny barvy]
![Projev změny barvy](./imgs/change_color.jpg)

## Nedostatky
- Stav se ukládá jen do mcu, po ztrátě napájení se obnoví výchozí stav, nikoliv poslední nastavený stav
- Webové rozhraní je generováno na serveru a tudíž, jakákoliv změna vyvolá refresh celé stránky a neukazuje aktuální hodnoty v reálném čase
- Není možné propojit přijatá data s nastavovacím prvkem pro danou věc
- REST API běžící na mcu není ideální způsob komunikace, ale nepodařilo se mi zprovoznit MQTT, wio terminál používá netradiční WiFi koprocesor
- Strohé UI

### Použití jazykových modelů
Při tvorbě tohoto projektu byly použity jazykové modely pro:
- Tvorbu CSS (stylizování vzhledu web ui)
- Py kód pro převod formátů barev 
- Překlad chybových hlášek do pochopitelnější formy

import math
import time
from bs4 import BeautifulSoup
from selenium import webdriver
from geopy.geocoders import Nominatim
from math import radians, cos, sin, asin, sqrt

from concurrent.futures import ThreadPoolExecutor
UP = '\033[1A'
CLEAR = '\x1b[2K'
excludeNonFreq = True
def loadingBar(percent, length):
    percent = float(percent)
    length = int(length)
    numOfSpaces = int(str(percent/(100/length)).split('.')[0])
    numofnoSpaces = length - numOfSpaces
    shadedSpaces = []
    nonShadedSpaces = []
    for i in range(numOfSpaces):
        shadedSpaces.append(' ')
    for i in range(numofnoSpaces):
        nonShadedSpaces.append(' ')
    shadedSpaces = ''.join(shadedSpaces)
    nonShadedSpaces = ''.join(nonShadedSpaces)
    progressBar = '|' + '\x1b[0;31;41m' + shadedSpaces + '\x1b[0m'+ nonShadedSpaces +'|' + str(percent) + '%'
    return progressBar
def coordsToAddress(lat, lon):
  geolocator = Nominatim(user_agent="Your_Name")
  location = geolocator.reverse(f"{lat}, {lon}")
  address = location.raw['address']
  city = address.get('city', '')
  state = address.get('state', '')
  country = address.get('country', '')
  zipcode = address.get('postcode')
  if country == 'United States':
    country = "USA"
  array = [country, state, zipcode, city]
  return array
def distance_between(latA, lonA, latB, lonB):
    y = abs(latA-latB) ** 2
    x = abs(lonA-lonB) ** 2
    return math.sqrt(x + y)
def distance(lat1, lat2, lon1, lon2):
    lon1 = radians(float(lon1))
    lon2 = radians(float(lon2))
    lat1 = radians(float(lat1))
    lat2 = radians(float(lat2))
      

    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
 
    c = 2 * asin(sqrt(a))
    r = 6371
      
    return(c * r)
def degree_cleanup(measurment):
    asdf = []
    degrees = []
    minuits = []
    seconds = []
    for i in measurment:
        asdf.append(i)
    letter = asdf[0]
    x = 2
    while asdf[x] != ' ':
        degrees.append(asdf[x])
        x = x + 1
    minuits.append(asdf[x + 1])
    minuits.append(asdf[x + 2])
    seconds.append(asdf[x + 5])
    seconds.append(asdf[x + 6])
    deg = ''.join(degrees)
    min = ''.join(minuits)
    sec = ''.join(seconds)
    min = int(min) * 0.01666666666
    sec = int(sec) * 0.000277777778
    output = int(deg) + min + sec
    if letter == 'S' or letter == 'W':
        output = -output
    return output
def dCoords(cleanedcoord, LAToLON):
    #has to be cleaned
    if LAToLON.lower() == 'lon':
        dCoord = float(cleanedcoord) + 180
    elif LAToLON.lower() == 'lat':
        dCoord = float(cleanedcoord) + 90
    return dCoord
def percent(a, b):
    c = a/b
    c = c * 100
    c = int(c)
    return(c)
def city_to_coords(city, state, country):
    try:
        geolocator = Nominatim(user_agent="Your_Name")
        location = geolocator.geocode(city+','+state+','+ country)
        return [location.latitude, location.longitude, False]
    except:
        return ['', '', True]
#if city_to_coords(values)[2] == False:
    
print()
print()
print()
while True:
    
    options = webdriver.ChromeOptions()
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    #driver = webdriver.Chrome(executable_path='<path-to-chrome>', options=options)
    driver = webdriver.Chrome(options=options)
    driver.get('https://www.yaesu.com/jp/en/wires-x/id/active_node.php')
    time.sleep(1)
    print(UP, end=CLEAR)
    print(UP, end=CLEAR)
    print('Welcome to the WIRES-X ACTIVE NODE ID LIST web-scraper. This program, after asking you a series of questions will find a HAM radio repeater that is nearest to you in your state.')
    print()
    ui = input('Would you like to exclude ones without a frequency? (y/n) (y is recommended)   ')
    print(UP, end=CLEAR)
    measuringSystem = input('Imerial or Metric (i/m)-->  ')
    print(UP, end=CLEAR)

    try:
        if ui.lower() == 'n':
            excludeNonFreq = False
    except:
        excludeNonFreq = True
    coordAccess = input('Do you have access to your coords, if yes type "y", if not type "n". If you do the calculation will be more accurate (y/n) --> ')
    print(UP, end=CLEAR)
    if coordAccess.lower() == 'y':
        format = input('In what format would you like to type the coords in, time (deg - hours - minuites - seconds) or degrees (time/degrees) --> ')
        print(UP, end=CLEAR)
        if format.lower() == 'time':
            userCoordsLa = input('Type your latitude ex: (N: 00 00{0} 00") -->  '.format("'"))
            userCoordsLa = degree_cleanup(userCoordsLa)
            print(UP, end=CLEAR)
            DuserCoordsLat = dCoords(userCoordsLa, 'lat')
            userCoordsLo = input('Type your longitude ex: (W: 00 00{0} 00") -->  '.format("'"))
            userCoordsLo = degree_cleanup(userCoordsLo)
            print(UP, end=CLEAR)
            DuserCoordsLon = dCoords(userCoordsLo, 'lon')
            addy = coordsToAddress(userCoordsLa, userCoordsLo)
            ui1 = addy[0]
            ui2 = addy[1]
            ui3 = addy[3]
        elif format.lower() == 'degrees':
            userCoordsLa = input('Type your latitude -->  ')
            DuserCoordsLat = dCoords(userCoordsLa, 'lat')
            print(UP, end=CLEAR)
            userCoordsLo = input('Type your longitude -->  ')
            DuserCoordsLon = dCoords(userCoordsLo, 'lon')
            print(UP, end=CLEAR)
            addy = coordsToAddress(userCoordsLa, userCoordsLo)
            ui1 = addy[0]
            ui2 = addy[1]
            ui3 = addy[3]
        else:
            print('You typed something incorrectly')
            break

    #excludeNonFreq = True
    if coordAccess.lower() != 'y':
        ui1 = input('What country are you in?   ')
        print(UP, end=CLEAR)
        ui2 = input('What state? ')
        print(UP, end=CLEAR)
        ui3 = input('What city? ')
        print(UP, end=CLEAR)
    print(ui1, ui2, ui3)
    print()
    u = city_to_coords(ui3, ui2, ui1)
    userCoordsLa = u[0]
    userCoordsLo = u[1]
    if u[2] != True:
        if coordAccess.lower() != 'y':
            DuserCoordsLat = dCoords(u[0], 'lat')
            DuserCoordsLon = dCoords(u[1], 'lon')
    else:
        print("Your location was mis-typed")
        break
    print('proccessing...')
    
    content = driver.page_source
    #print(content)
    soup = BeautifulSoup(content, 'lxml')
    loi = soup.find_all('tr')
    x = 1
    NODEID = []
    DTMFID = []
    ANA_DIG = []
    CALLSIGN = []
    CITY = []
    STATE = []
    COUNTRY = []
    FREQ = []
    SQL = []
    LAT = []
    LON = []
    LATD = []
    LOND = []
    COMMENT = []
    EXACT_COORDS = []
    COORD_FAILED = []

    print(UP, end=CLEAR)
    

    def analyze(x):
        tag = loi[x].find_all('td')
        freq = tag[7].text
        try:
            lon = tag[10].text[:-1]
        except:
            lon = ''
        if tag[6].text == ui1 and tag[5].text == ui2:
            if excludeNonFreq == True:
                if freq == '':
                    x += 1
                    return False
                if lon == '' or lon == "E:001 01' 01" or lon == "E:000 00' 00" or lon == ' ':
                    city_to_coords_output = city_to_coords(tag[4].text, tag[5].text, tag[6].text)
                    if city_to_coords_output[2]:
                        x += 1
                        return False
                    NODEID.append(tag[0].text)
                    DTMFID.append(tag[1].text)
                    CALLSIGN.append(tag[2].text)
                    ANA_DIG.append(tag[3].text)
                    CITY.append(tag[4].text)
                    STATE.append(tag[5].text)
                    COUNTRY.append(tag[6].text)
                    FREQ.append(tag[7].text)
                    SQL.append(tag[8].text)
                    LAT.append(city_to_coords_output[0])
                    LON.append(city_to_coords_output[1])
                    COMMENT.append(tag[11].text)
                    EXACT_COORDS.append(False)
                    COORD_FAILED.append(city_to_coords_output[2])
                    LATD.append(dCoords(city_to_coords_output[0], 'lat'))
                    LOND.append(dCoords(city_to_coords_output[1], 'lon'))
                else:
                    NODEID.append(tag[0].text)
                    DTMFID.append(tag[1].text)
                    CALLSIGN.append(tag[2].text)
                    ANA_DIG.append(tag[3].text)
                    CITY.append(tag[4].text)
                    STATE.append(tag[5].text)
                    COUNTRY.append(tag[6].text)
                    FREQ.append(tag[7].text)
                    SQL.append(tag[8].text)
                    LAT.append(degree_cleanup(tag[9].text))
                    LON.append(degree_cleanup(lon))
                    COMMENT.append(tag[11].text)
                    EXACT_COORDS.append(True)
                    COORD_FAILED.append(False)
                    LATD.append(dCoords(degree_cleanup(tag[9].text), 'lat'))
                    LOND.append(dCoords(degree_cleanup(lon), 'lon'))
            else:
                if lon == '' or lon == "E:001 01' 01" or lon == "E:000 00' 00" or lon == ' ':
                    city_to_coords_output = city_to_coords(tag[4].text, tag[5].text, tag[6].text)
                    if city_to_coords_output[2] == True:
                        x = x + 1
                        return False
                    NODEID.append(tag[0].text)
                    DTMFID.append(tag[1].text)
                    CALLSIGN.append(tag[2].text)
                    ANA_DIG.append(tag[3].text)
                    CITY.append(tag[4].text)
                    STATE.append(tag[5].text)
                    COUNTRY.append(tag[6].text)
                    FREQ.append(tag[7].text)
                    SQL.append(tag[8].text)
                    LAT.append(city_to_coords_output[0])
                    LON.append(city_to_coords_output[1])
                    COMMENT.append(tag[11].text)
                    EXACT_COORDS.append(False)
                    COORD_FAILED.append(city_to_coords_output[2])
                    LATD.append(dCoords(city_to_coords_output[0], 'lat'))
                    LOND.append(dCoords(city_to_coords_output[1], 'lon'))
                else:
                    NODEID.append(tag[0].text)
                    DTMFID.append(tag[1].text)
                    CALLSIGN.append(tag[2].text)
                    ANA_DIG.append(tag[3].text)
                    CITY.append(tag[4].text)
                    STATE.append(tag[5].text)
                    COUNTRY.append(tag[6].text)
                    FREQ.append(tag[7].text)
                    SQL.append(tag[8].text)
                    LAT.append(degree_cleanup(tag[9].text))
                    LON.append(degree_cleanup(lon))
                    COMMENT.append(tag[11].text)
                    EXACT_COORDS.append(True)
                    COORD_FAILED.append(False)
                    LATD.append(dCoords(degree_cleanup(tag[9].text), 'lat'))
                    LOND.append(dCoords(degree_cleanup(lon), 'lon'))
        print(UP, end=CLEAR)
        x = x + 1   
        print(f'Scanning Repeater Id {tag[0].text} Progress: {loadingBar(percent(x, len(loi)), 40)}')
        return True
    
    with ThreadPoolExecutor() as executor:
        returnedArray = list(executor.map(analyze, [x for x in range(1, len(loi))]))
    print("\n\n\n" + "="*20 + "\n\n\n")
    
    bestOption = 0
    lowest = distance_between(DuserCoordsLat, DuserCoordsLon, LATD[0], LOND[0])
    x = 1
    while x != len(LATD):
        if distance_between(DuserCoordsLat, DuserCoordsLon, LATD[x], LOND[x]) < lowest:
            lowest = distance_between(DuserCoordsLat, DuserCoordsLon, LATD[x], LOND[x])
            bestOption = x
        elif distance_between(DuserCoordsLat, DuserCoordsLon, LATD[x], LOND[x]) == lowest:
            lowest = distance_between(DuserCoordsLat, DuserCoordsLon, LATD[x], LOND[x])
            bestOption = x
        x = x + 1
    #print(LAT)
    #print(LON)

    print('Out of all the Wires X repeaters I found that the closest one happens to be {0} around {1} km away. The following contains information about this repeater:'.format(CALLSIGN[bestOption], distance(LAT[bestOption], userCoordsLa, LON[bestOption], userCoordsLo)))
    print('Call Sign: {0} \nLocation: {1}, {2}, {3} at coordinates lat: {12} lon: {13} \nFreq(MHz): {4} SQL: {5} Analog/Digital: {9} \nIf False exact coordinates of repeater are unknown(less acurate): {6} \nNODE ID: {7} \nDTMF ID: {8} \nComment: {10} \nPotential Error: {11}'.format(CALLSIGN[bestOption], CITY[bestOption], STATE[bestOption], COUNTRY[bestOption], FREQ[bestOption], SQL[bestOption], EXACT_COORDS[bestOption], NODEID[bestOption], DTMFID[bestOption], ANA_DIG[bestOption], COMMENT[bestOption], COORD_FAILED[bestOption], LAT[bestOption], LON[bestOption]))
    break
print()
print('closing program....')
time.sleep(1)
try:
    complete_cnic = (input("Enter the CNIC number without dashes : "))
    if len(complete_cnic) == 13 :
        print("CNIC entered Successfully")
    else:
        print("Error: Your value must be exactly 13 digit!")
        exit() # Stops execution so the program doesn't crash on subsequent lines
except Exception as e:
    print("An error occurred:", e)
except NameError:
    print("Error: something went wrong!")
    
print(complete_cnic)

# Province : The first CNIC digit tells about the province where we live in
province_data = ["Null", "Khuber PakhtunKhwa", "FATA", "Punjab", "Sindh", "Balochistan", "Islamabad", "Gilgit-Baltistan", "Azad Jammu & Kashmir"]
cnic_1st_digit = int(complete_cnic[0])
print(f"Province : {province_data[cnic_1st_digit]}")



# The 2nd Digit: Administrative Divisions
divisions_data = ["Null","Null","Null","Null","Null","Null","Null","Null","Null","Null","Null",
                  "Peshawar Division", "Malakand Division", "Hazara Division","Mardan Division", 
                  "Kohat Division","Bannu Division","Dera Ismail Khan (D.I. Khan) Division",
                  "Null","Null","Null","Null","Null","Null","Null","Null","Null","Null","Null","Null",
                  "Null","Bahawalpur Division","Dera Ghazi Khan (D.G. Khan) Division","Faisalabad Division",
                  "Gujranwala / Gujrat Division","Lahore Division","Multan Division","Rawalpindi Division",
                  "Sahiwal Division","Sargodha Division","Null","Hyderabad Division","Karachi Division",
                  "Sukkur Division","Larkana Division","Mirpur Khas Division","Shaheed Benazirabad (Nawabshah) Division",
                  "Banbhore Division","Null","Null","Null","Quetta Division","Kalat Division","Makran Division",
                  "Naseerabad Division","Zhob Division","Sibi Division","Rakhshan Division","Null","Null","Null",
                  "Islamabad Capital Territory","Null","Null","Null","Null","Null","Null","Null","Null","Null",
                  "Gilgit-Baltistan Region","Null","Null","Null","Null","Null","Null","Null","Null","Null",
                  "Azad Jammu & Kashmir Divisions (Mirpur, Muzaffarabad, Poonch)","Azad Jammu & Kashmir Divisions (Mirpur, Muzaffarabad, Poonch)"]
a = complete_cnic[0] + complete_cnic[1]
cnic_2nd_digit = int(a)
print(f"Division : {divisions_data[cnic_2nd_digit]}")



# The 3rd Digit : Districts (Zilla)
districts_data = {
    111 : "Charsadda District", 112 : "Nowshera District", 113 : "Peshawar District",
    114 : "Mohmand District (Merged FATA Agency)", 115 : "Khyber District (Merged FATA Agency)",
    121 : "Chitral Lower / Chitral Upper District", 122 : "Dir Lower District", 123 : "Dir Upper District",
    124 : "Malakand District", 125 : "Buner District", 126 : "Shangla District", 127 : "Swat District",
    128 : "Bajaur District (Merged FATA Agency)", 131 : "Abbottabad District", 132 : "Battagram District", 
    133 : "Haripur District", 134 : "Mansehra District", 135 : "Kohistan (Upper / Lower / Kolai-Palas) District",
    136 : "Torghar District", 141 : "Mardan District", 142 : "Swabi District", 151 : "Hangu District",
    152 : "Karak District", 153 : "Kohat District", 154 : "Kurram District (Merged FATA Agency)",
    155 : "Orakzai District (Merged FATA Agency)", 161 : "Bannu District", 162 : "Lakki Marwat District",
    163 : "North Waziristan District (Merged FATA Agency)", 171 : "Dera Ismail Khan District", 
    172 : "Tank District", 173 : "South Waziristan (Upper / Lower) District (Merged FATA Agency)",
    311 : "Bahawalnagar District", 312 : "Bahawalpur District", 313 : "Rahim Yar Khan District",
    321 : "Dera Ghazi Khan District", 322 : "Layyah District", 323 : "Muzaffargarh / Kot Addu District",
    324 : "Rajanpur District", 331 : "Faisalabad District", 332 : "Jhang District", 333 :"Toba Tek Singh District",
    334 : "Chiniot District", 341 : "Gujranwala District", 342 : "Gujrat District", 343 : "Hafizabad District",
    344 : "Mandi Bahauddin District", 345 : "Narowal District", 346 : "Sialkot District", 347 : "Wazirabad District",
    351 : "Kasur District", 352 :"Lahore District", 353 :"Nankana Sahib District", 354 : "Sheikhupura District",
    361 : "Khanewal District", 362 : "Multan District", 363 : "Lodhran District", 364 : "Vehari District",
    371 : "Attock District", 372 : "Chakwal / Tala Gang District", 373 : "Jhelum District", 374 : "Rawalpindi / Murree District",
    381 :"Okara District", 382 : "Sahiwal District", 383 : "Pakpattan District", 391 : "Bhakkar District",
    392 : "Khushab District", 393 : "Mianwali District", 394 : "Sargodha District", 411 : "Badin District", 412 : "Hyderabad District",
    413 : "Jamshoro District", 414 : "Matiari District", 415 : "Tando Allahyar District", 416 : 'Tando Muhammad Khan District',
    417 : "Thatta District (Historically linked prior to Banbhore separation)", 418 : "Sujawal District (Historically linked prior to Banbhore separation)",
    421 : "Karachi Central District", 422 : "Karachi East District", 423 : "Karachi South District", 424 :"Karachi West District",
    425 : "Korangi District", 426 : "Malir District", 427 : "Keamari District", 431 : "Ghotki District", 432 : "Khairpur District",
    433  : "Sukkur District", 441 : "Jacobabad District", 442 : "Kashmore District", 443 : "Larkana District", 444 : "Qambar Shahdadkot District",
    445 : "Shikarpur District", 451 : "Mirpur Khas District", 452 : "Tharparkar District", 453 : "Umerkot District", 461 : "Naushahro Feroze District",
    462 : "Sanghar District", 463 : "Shaheed Benazirabad District", 471 : "Thatta District (Modern registration allocation)", 
    472 : "Sujawal District (Modern registration allocation)", 473 : "Badin District", 511 : "Chagai District", 512 : "Pishin District", 513 : "Quetta District",
    514 : "Killa Abdullah District", 515 : "Nushki District", 516 : "Chaman District", 521 : "Awaran District", 522 : "Kalat District", 523 : "Surab District",
    524 : "Khuzdar District", 525 : "Lasbela District", 526 : "Mastung District", 527 : "Hub District", 531 : "Gwadar District", 532 : "Kech (Turbat) District", 
    533 : "Panjgur District", 541 : "Kachhi (Bolan) District", 542 : "Jhal Magsi District", 543 : "Jaffarabad District", 544 : "Nasirabad District", 545 : "Sohbatpur District",
    546 : "Usta Muhammad District", 551 : "Barkhan District", 552 : "Killa Saifullah District", 553 : "Musakhel District", 554 : "Loralai District",  555 : "Sherani District",
    556 : "Zhob District", 557 : "Dukki District", 561 : "Dera Bugti District", 562 : "Kohlu District", 563 : "Sibi District", 564 : "Ziarat District", 565 : "Harnai District",
    571 : "Kharan District", 572 : "Washuk District", 573 : "Nushki District", 574 : "Chagai District", 611 : "Islamabad Federal Capital Area", 711 : "Gilgit District", 
    712 : 'Skardu District', 713 : "Ghizer District", 714 : 'Ghanche District', 715 : "Diamer District", 716 : "Astore District", 717 : "Hunza District", 718 : "Nagar District",
    719 : "Kharmang District / Shigar District", 811 : "Mirpur District", 812 : "Bhimber District", 813 : "Kotli District", 821 : "Muzaffarabad District", 822 : 'Bagh District', 
    823 : "Poonch (Rawalakot) District", 824 : "Sudhanoti District", 825 : "Neelum District", 826 : "Haveli District", 827 : "Jhelum Valley District", 
}
b = complete_cnic[0] + complete_cnic[1] + complete_cnic[2]
cnic_3rd_digit = int(b)
print(f"District : {districts_data[cnic_3rd_digit]}")




# The 4th Digit :  Tehsils
tehsils_data = {
    # 1. Khyber Pakhtunkhwa
    1111: "Charsadda Tehsil", 1112: "Shabqadar Tehsil", 1113: "Tangi Tehsil",
    1121: "Nowshera Tehsil", 1122: "Pabbi Tehsil", 1123: "Jehangira Tehsil",
    1131: "Peshawar Tehsil / City", 1132: "Shah Alam Tehsil", 1133: "Saddar Tehsil", 1134: "Badbher Tehsil", 1135: "Chamkani Tehsil",
    1141: "Ekka Ghund Tehsil", 1142: "Halimzai Tehsil", 1143: "Safi Tehsil",
    1151: "Bara Tehsil", 1152: "Landi Kotal Tehsil", 1153: "Jamrud Tehsil",
    1211: "Chitral Tehsil", 1212: "Drosh Tehsil", 1213: "Mastuj Tehsil (Upper Chitral)",
    1221: "Timergara Tehsil", 1222: "Adenzai Tehsil", 1223: "Lal Qila Tehsil",
    1231: "Dir Tehsil", 1232: "Sharingal Tehsil", 1233: "Wari Tehsil",
    1241: "Batkhela Tehsil", 1242: "Sam Ranizai Tehsil", 1243: "Swat Ranizai Tehsil",
    1251: "Daggar Tehsil", 1252: "Gagra Tehsil", 1253: "Khudu Khel Tehsil",
    1261: "Alpuri Tehsil", 1262: "Puran Tehsil", 1263: "Besham Tehsil",
    1271: "Babuzai Tehsil (Mingora)", 1272: "Barikot Tehsil", 1273: "Matta Tehsil", 1274: "Khwazakhela Tehsil", 1275: "Bahrain Tehsil",
    1281: "Khar Tehsil", 1282: "Nawagai Tehsil",
    1130: "Peshawar Municipal Corporation / City Area",
    1310: "Abbottabad Urban / City Center Area",
    1410: "Kohat Urban / City Center Area",
    1730: "Mardan Municipal Corporation / City Area",
    1311: "Abbottabad Tehsil", 1312: "Havelian Tehsil",
    1321: "Battagram Tehsil", 1322: "Allai Tehsil",
    1331: "Haripur Tehsil", 1332: "Ghazi Tehsil", 1333: "Khanpur Tehsil",
    1341: "Mansehra Tehsil", 1342: "Balakot Tehsil", 1343: "Oghi Tehsil", 1344: "Baffa Pakhal Tehsil",
    1351: "Dassu Tehsil (Upper)", 1352: "Pattan Tehsil (Lower)", 1353: "Palas Tehsil",
    1361: "Judba Tehsil", 1362: "Khander Tehsil",
    1411: "Mardan Tehsil", 1412: "Takht Bhai Tehsil", 1413: "Katlang Tehsil",
    1421: "Swabi Tehsil", 1422: "Lahor Tehsil", 1423: "Topi Tehsil", 1424: "Razar Tehsil",
    1511: "Hangu Tehsil", 1512: "Thall Tehsil",
    1521: "Karak Tehsil", 1522: "Banda Daud Shah Tehsil", 1523: "Takht-e-Nasrati Tehsil",
    1531: "Kohat Tehsil", 1532: "Lachi Tehsil",
    1541: "Upper Kurram Tehsil (Parachinar)", 1542: "Lower Kurram Tehsil", 1543: "Central Kurram Tehsil",
    1551: "Upper Orakzai Tehsil", 1552: "Lower Orakzai Tehsil",
    1611: "Bannu Tehsil", 1612: "Domel Tehsil",
    1621: "Lakki Marwat Tehsil", 1622: "Naurang Tehsil",
    1631: "Miranshah Tehsil", 1632: "Mir Ali Tehsil", 1633: "Razmak Tehsil",
    1711: "D.I. Khan Tehsil", 1712: "Paharpur Tehsil", 1713: "Kulachi Tehsil", 1714: "Daraban Tehsil",
    1721: "Tank Tehsil", 1722: "Jandola Tehsil",
    1731: "Wana Tehsil (Lower)", 1732: "Ladha Tehsil (Upper)", 1733: "Sarwakai Tehsil",

    # 2. Punjab
    3111: "Bahawalnagar Tehsil", 3112: "Chishtian Tehsil", 3113: "Fort Abbas Tehsil", 3114: "Haroonabad Tehsil", 3115: "Minchinabad Tehsil",
    3121: "Bahawalpur Saddar / City Tehsil", 3122: "Ahmadpur East Tehsil", 3123: "Hasilpur Tehsil", 3124: "Khairpur Tamewali Tehsil", 3125: "Yazman Tehsil",
    3131: "Rahim Yar Khan Tehsil", 3132: "Khanpur Tehsil", 3133: "Liaquatpur Tehsil", 3134: "Sadiqabad Tehsil",
    3211: "D.G. Khan Tehsil", 3212: "Taunsa Tehsil (Legacy data allocation)", 3213: "Kot Chutta Tehsil",
    3221: "Layyah Tehsil", 3222: "Choubara Tehsil", 3223: "Karor Lal Esan Tehsil",
    3231: "Muzaffargarh Tehsil", 3232: "Alipur Tehsil", 3233: "Jatoi Tehsil", 3234: "Kot Addu Tehsil",
    3241: "Rajanpur Tehsil", 3242: "Jampoor Tehsil", 3243: "Rojhan Tehsil",
    3311: "Faisalabad City / Saddar Tehsil", 3312: "Chak Jhumra Tehsil", 3313: "Jaranwala Tehsil", 3314: "Samundri Tehsil", 3315: "Tandlianwala Tehsil",
    3321: "Jhang Tehsil", 3322: "Shorkot Tehsil", 3323: "Ahmadpur Sial Tehsil", 3324: "18-Hazari Tehsil",
    3331: "Toba Tek Singh Tehsil", 3332: "Gojra Tehsil", 3333: "Kamalia Tehsil", 3334: "Pir Mahal Tehsil",
    3341: "Chiniot Tehsil", 3342: "Bhowana Tehsil", 3343: "Lalian Tehsil",
    3411: "Gujranwala City / Saddar Tehsil", 3412: "Kamoke Tehsil", 3413: "Nowshera Virkan Tehsil",
    3421: "Gujrat Tehsil", 3422: "Kharian Tehsil", 3423: "Sarai Alamgir Tehsil",
    3431: "Hafizabad Tehsil", 3432: "Pindi Bhattian Tehsil",
    3130: "Bahawalpur Municipal Corporation / City Area", 3230: "Muzaffargarh Urban / City Center Area",
    3310: "Faisalabad Metropolitan / City Area",
    3410: "Gujranwala Municipal Corporation / City Area", 3520: "Lahore Metropolitan / City Area",
    3620: "Multan Metropolitan / City Area", 3740: "Rawalpindi Municipal Corporation / City Area",
    3830: "Sargodha Municipal Corporation / City Area",
    3441: "Mandi Bahauddin Tehsil", 3442: "Malakwal Tehsil", 3443: "Phalia Tehsil",
    3451: "Narowal Tehsil", 3452: "Shakargarh Tehsil", 3453: "Zafarwal Tehsil",
    3461: "Sialkot Tehsil", 3462: "Daska Tehsil", 3463: "Pasrur Tehsil", 3464: "Sambrial Tehsil",
    3471: "Wazirabad Tehsil", 3472: "Ali Pur Chatta Tehsil",
    3511: "Kasur Tehsil", 3512: "Chunian Tehsil", 3513: "Pattoki Tehsil", 3514: "Kot Radha Kishan Tehsil",
    3521: "Lahore City Tehsil", 3522: "Lahore Cantt Tehsil", 3523: "Model Town Tehsil", 3524: "Shalimar Tehsil", 3525: "Raiwind Tehsil",
    3531: "Nankana Sahib Tehsil", 3532: "Shah Kot Tehsil", 3533: "Sangla Hill Tehsil",
    3541: "Sheikhupura Tehsil", 3542: "Ferozewala Tehsil", 3543: "Muridke Tehsil", 3544: "Sharakpur Tehsil", 3545: "Safdarabad Tehsil",
    3611: "Khanewal Tehsil", 3612: "Kabirwala Tehsil", 3613: "Mian Channu Tehsil", 3614: "Jahanian Tehsil",
    3621: "Multan City / Saddar Tehsil", 3622: "Shujabad Tehsil", 3623: "Jalalpur Pirwala Tehsil",
    3631: "Lodhran Tehsil", 3632: "Dunyapur Tehsil", 3633: "Karor Pacca Tehsil",
    3641: "Vehari Tehsil", 3642: "Burewala Tehsil", 3643: "Mailsi Tehsil",
    3711: "Attock Tehsil", 3712: "Fateh Jang Tehsil", 3713: "Hassan Abdal Tehsil", 3714: "Jand Tehsil", 3715: "Pindi Gheb Tehsil", 3716: "Hazro Tehsil",
    3721: "Chakwal Tehsil", 3722: "Choa Saidan Shah Tehsil", 3723: "Kallar Kahar Tehsil", 3724: "Tala Gang Tehsil",
    3731: "Jhelum Tehsil", 3732: "Dina Tehsil", 3733: "Sohawa Tehsil", 3734: "Pind Dadan Khan Tehsil",
    3741: "Rawalpindi Tehsil", 3742: "Gujar Khan Tehsil", 3743: "Kahuta Tehsil", 3744: "Kotli Sattian Tehsil", 3745: "Murree Tehsil", 3746: "Taxila Tehsil", 3747: "Kallar Syedan Tehsil",
    3811: "Okara Tehsil", 3812: "Depalpur Tehsil", 3813: "Renala Khurd Tehsil",
    3821: "Sahiwal Tehsil", 3822: "Chichawatni Tehsil", 3831: "Pakpattan Tehsil", 3832: "Arifwala Tehsil",
    3911: "Bhakkar Tehsil", 3912: "Darya Khan Tehsil", 3913: "Kaloorkot Tehsil", 3914: "Mankera Tehsil",
    3921: "Khushab Tehsil", 3922: "Noorpur Thal Tehsil", 3923: "Naushera Tehsil (Wadi-e-Soon)",
    3931: "Mianwali Tehsil", 3932: "Isakhel Tehsil", 3933: "Piplan Tehsil", 3941: "Sargodha Tehsil", 3942: "Bhalwal Tehsil", 3943: "Shahpur Tehsil", 3944: "Sahiwal Tehsil (Sargodha)", 
    3945: "Sillanwali Tehsil", 3946: "Kot Momin Tehsil", 3316: "Tandlianwala Tehsil",3545: "Sharakpur Tehsil", 3633: "Shujabad Tehsil", 3634: "Jalalpur Pirwala Tehsil",
    3651: "Sahiwal Tehsil", 3652: "Chichawatni Tehsil", 3661: "Arifwala Tehsil", 3662: "Pakpattan Tehsil", 3716: "Hazro Tehsil", 3747: "Kallor Kot Tehsil",

    # 3. Sindh
    4111: "Badin Taluka", 4112: "Matli Taluka", 4113: "Tando Bago Taluka", 4114: "Golarchi (Shaheed Fazil Rahujo) Taluka",
    4121: "Hyderabad City Taluka", 4122: "Hyderabad Latifabad Taluka", 4123: "Hyderabad Qasimabad Taluka", 4124: "Hyderabad Rural Taluka",
    4131: "Kotri Taluka", 4132: "Sehwan Taluka", 4133: "Thano Bula Khan Taluka",
    4141: "Matiari Taluka", 4142: "Hala Taluka", 4143: "Saeedabad Taluka",
    4151: "Tando Allahyar Taluka", 4152: "Jhando Mari Taluka", 4153: "Chamber Taluka",
    4161: "Tando Muhammad Khan Taluka", 4162: "Bulri Shah Karim Taluka",
    4211: "Saddar Sub-Division / Zone", 4212: "Arambagh Sub-Division",
    4221: "Gulshan-e-Iqbal Sub-Division", 4222: "Jamshed Sub-Division",
    4231: "Lyari Sub-Division", 4241: "Orangi Sub-Division", 4242: "Site Sub-Division",
    4251: "Korangi Sub-Division", 4252: "Landhi Sub-Division",
    4261: "Malir Sub-Division", 4262: "Bin Qasim Sub-Division",
    4271: "Keamari Sub-Division",  4120: "Hyderabad Municipal Corporation / City Area",
    4220: "Karachi Central / Urban Area Core", 4320: "Sukkur Municipal Corporation / City Area",
    4410: "Mirpurkhas Urban / City Center Area",
    4311: "Ghotki Taluka", 4312: "Mirpur Mathelo Taluka", 4313: "Ubauro Taluka", 4314: "Daharki Taluka",
    4321: "Khairpur Taluka", 4322: "Gambat Taluka", 4323: "Kot Diji Taluka", 4324: "Sobhodero Taluka", 4325: "Kingri Taluka",
    4331: "Sukkur City / New Sukkur Taluka", 4332: "Rohri Taluka", 4333: "Pano Aqil Taluka",
    4411: "Jacobabad Taluka", 4412: "Garhi Khairo Taluka", 4413: "Thul Taluka",
    4421: "Kandhkot Taluka", 4422: "Kashmore Taluka", 4423: "Tangwani Taluka",
    4431: "Larkana Taluka", 4432: "Ratodero Taluka", 4433: "Dokri Taluka",
    4441: "Qambar Taluka", 4442: "Shahdadkot Taluka", 4443: "Mirokhan Taluka",
    4451: "Shikarpur Taluka", 4452: "Khanpur Taluka", 4453: "Garhi Yasin Taluka",
    4511: "Mirpur Khas Taluka", 4512: "Digri Taluka", 4513: "Kotli Ghulam Mohammad Taluka",
    4521: "Mithi Taluka", 4522: "Diplo Taluka", 4523: "Chachro Taluka", 4524: "Nagarparkar Taluka",
    4531: "Umerkot Taluka", 4532: "Pithoro Taluka", 4533: "Samaro Taluka",
    4611: "Naushahro Feroze Taluka", 4612: "Moro Taluka", 4613: "Bhiria Taluka",
    4621: "Sanghar Taluka", 4622: "Shahdadpur Taluka", 4623: "Tando Adam Taluka", 4624: "Sinjhoro Taluka",
    4631: "Nawabshah Taluka", 4632: "Sakrand Taluka", 4633: "Kazi Ahmed Taluka",
    4711: "Thatta Taluka (Modern Allocation)", 4712: "Mirpur Sakro Taluka",
    4721: "Sujawal Taluka (Modern Allocation)", 4722: "Jati Taluka", 4723: "Shah Bandar Taluka",

    # 4. Balochistan
    5111: "Chagai Tehsil", 5112: "Dalbandin Tehsil",
    5121: "Pishin Tehsil", 5122: "Huramzai Tehsil", 5123: "Barshore Tehsil",
    5131: "Quetta City Tehsil", 5132: "Quetta Saddar Tehsil", 5133: "Panjpai Tehsil",
    5141: "Killa Abdullah Tehsil", 5142: "Gulistan Tehsil",
    5151: "Nushki Tehsil", 5130: "Quetta Municipal Corporation / City Area",
    5161: "Chaman City Tehsil", 5221: "Kalat Tehsil", 5222: "Mangochar Tehsil", 5241: "Khuzdar Tehsil", 5242: "Wadh Tehsil",
    5243: "Nal Tehsil", 5251: "Bela Tehsil", 5252: "Uthal Tehsil",
    5311: "Gwadar Tehsil", 5312: "Pasni Tehsil", 5313: "Ormara Tehsil", 5314: "Jiwani Tehsil",
    5321: "Turbat Tehsil", 5322: "Buleda Tehsil", 5323: "Tump Tehsil",
    5331: "Panjgur Tehsil", 5332: "Gowan Tehsil", 5411: "Dhadar Tehsil", 5412: "Machh Tehsil",
    5431: "Dera Allah Yar Tehsil", 5432: "Jhat Pat Tehsil", 5441: "Dera Murad Jamali Tehsil", 5442: "Tamboo Tehsil",
    5521: "Killa Saifullah Tehsil", 5522: "Muslim Bagh Tehsil", 5541: "Loralai Tehsil", 5542: "Bori Tehsil",
    5561: "Zhob Tehsil", 5562: "Sambaza Tehsil", 5631: "Sibi Tehsil", 5632: "Kutmandi Tehsil",
    5641: "Ziarat Tehsil", 5642: "Sinjavi Tehsil",

    # 5. Islamabad, GB, & AJK
    6111: "Islamabad Urban Sector Zone", 6112: "Islamabad Rural Zone I (Nilore/Sihala)", 6113: "Islamabad Rural Zone II (Bhara Kahu)", 6114: "Islamabad Rural Zone III (Tarnol)",
    7111: "Gilgit Tehsil", 7112: "Danyore Tehsil", 7113: "Juglot Tehsil",
    7121: "Skardu Tehsil", 7122: "Rondu Tehsil",
    7131: "Punial Tehsil", 7132: "Ishkoman Tehsil", 7133: "Gupis Tehsil",
    7171: "Aliabad Tehsil", 7172: "Gojal Tehsil (Gulmit)",
    8111: "Mirpur Tehsil", 8112: "Dadyal Tehsil",
    8121: "Bhimber Tehsil", 8122: "Barnala Tehsil", 8123: "Samahni Tehsil",
    8131: "Kotli Tehsil", 8132: "Sehnsa Tehsil", 8133: "Charhoi Tehsil",
    8211: "Muzaffarabad Tehsil", 8212: "Naseerabad Tehsil",
    8231: "Rawalakot Tehsil", 8232: "Hajira Tehsil", 8233: "Abbaspur Tehsil",
}
c = complete_cnic[0] +complete_cnic[1]+complete_cnic[2]+complete_cnic[3]
cnic_4th_digit = int(c)
print(f"Tehsil : {tehsils_data[cnic_4th_digit]}")


#  The 5th Digit : Union Concils
union_concil_data = {
    
    # LAHORE DISTRICT (352) - COMPLETE 5-DIGIT CORE URBAN & SUB-ZONES
    
    35201: "Lahore Cantonment / Gulberg / Walton Board Areas",
    35202: "Lahore Old City Core / Ravi Zone / Data Darbar Municipal Areas",
    35203: "Lahore Shalimar / Baghbanpura / Harbanspura Urban Zones",
    35204: "Lahore Nishtar / Model Town / Township Municipal Sectors",
    35205: "Lahore Allama Iqbal Town / Sabzazar / Samanabad Sectors",
    35206: "Lahore Wagah Border Rural-Urban Transition Fringe Zonal Areas",
    35211: "Lahore City Tehsil Administration Regional Boundary",
    35212: "Lahore Cantonment Sector Regional Rural Outskirts",
    35213: "Raiwind City Center / Central Town Headquarters Area",
    35214: "Raiwind Rural Union Councils / Tablighi Markaz Perimeter Area",

    
    # RAWALPINDI DISTRICT (374) & ISLAMABAD CAPITAL (611)
    
    61101: "Islamabad Urban Sectors Core (E, F, G, H, I Sectors Division)",
    61102: "Islamabad Rural Zone I (Nilore, Sihala, Kahuta Highway Corridor)",
    61103: "Islamabad Rural Zone II (Bhara Kahu, Murree Expressway Perimeter)",
    61104: "Islamabad Rural Zone III (Tarnol, Fateh Jang Road Belt)",
    37401: "Rawalpindi Municipal Corporation Core City Area",
    37402: "Rawalpindi Cantonment Board / Chaklala Garrison Areas",
    37411: "Rawalpindi Saddar & Regional Rural Outskirts Sector",
    37421: "Gujar Khan City Center & Primary Urban Registry",
    37422: "Gujar Khan Regional Sub-Tehsil / Rural Union Councils Area",
    37451: "Murree City Hill Station Municipal Zone",
    37452: "Kotli Sattian / Kahuta Mountainous Regional Sectors",

    # KARACHI DIVISION (421 - 427) REGIONAL URBAN BLOCKS
   
    42101: "Karachi Central - North Nazimabad / Federal B Area Core",
    42102: "Karachi Central - Gulberg / Liaquatabad Sub-Divisions Area",
    42201: "Karachi East - Gulshan-e-Iqbal / Jamshed Quarters Core City Area",
    42202: "Karachi East - Firozabad / Bahadurabad Commercial Sector Areas",
    42301: "Karachi South - Saddar / Clifton / DHA Phase I-VIII Blocks",
    42302: "Karachi South - Lyari / Old Quarter Registration Zones",
    42401: "Karachi West - Orangi Town / Baldia Sector Municipalities",
    42402: "Karachi West - SITE Industrial Area Sector Core",
    42501: "Korangi District - Landhi / Shah Faisal Town Sector Area",
    42601: "Malir District - Bin Qasim / Airport Cantonment Sub-Division Area",
    42701: "Keamari District - Karachi Port / Mauripur Marine Outskirts",

    
    # FAISALABAD, MULTAN & GUJRANWALA DIVISION MAJOR URBAN BLOCKS
    
    33101: "Faisalabad City Core / Clock Tower Municipal Circle Areas",
    33102: "Faisalabad Cantonment / Civil Lines Registration Sectors",
    33111: "Faisalabad Saddar / Rural Perimeter Union Councils",
    33121: "Jaranwala Town Central Headquarters Base",
    33122: "Jaranwala Regional Agricultural Belt Rural Sub-Zones",
    36201: "Multan City Core / Shah Rukn-e-Alam Municipal Circle Area",
    36202: "Multan Cantonment / Garrison Housing Sectors Area",
    36211: "Multan Saddar Regional Sub-District Rural Zones",
    34101: "Gujranwala City Center / Satellite Town Central Circles",
    34102: "Gujranwala Cantonment Board Perimeter Areas",
    34111: "Kamoke Municipal Urban Center / G.T. Road Transit Sector",
    34611: "Sialkot Cantonment Board & City Center Commercial Core",

    
    # PESHAWAR, SARGODHA, HYDERABAD & QUETTA MAJOR URBAN BLOCKS
    
    11301: "Peshawar City Cantonment / University Town Institutional Area",
    11302: "Peshawar Walled City Core / Hayatabad Phase I-VII Sectors",
    11311: "Peshawar Saddar Regional / Rural Outbound Union Councils",
    38301: "Sargodha City Core / PAF Base Mushaf Security Perimeter Area",
    41201: "Hyderabad City / Latifabad Sub-Division Municipal Core Area",
    41202: "Hyderabad Qasimabad / Jamshoro Highway Inbound Sectors",
    51301: "Quetta Cantt / Staff College Elite Garrison Security Zone",
    51302: "Quetta City / Satellite Town / Hazara Town Central Districts"
}

d = complete_cnic[0] +complete_cnic[1]+complete_cnic[2]+complete_cnic[3] + complete_cnic[4]
cnic_5th_digit = int(d)
if cnic_5th_digit in union_concil_data:
    print(f"Union Concil : {union_concil_data[cnic_5th_digit]}")
else:
    print(f"Union Concil : {tehsils_data[cnic_4th_digit]}","(Local Village Sector)")


# Last Digit : Gender
d = complete_cnic[12]
last_digit = int(d)
if(last_digit%2==0):
    print("Gender : Female")
else: 
    print("Gender : Male")
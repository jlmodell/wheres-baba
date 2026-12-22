# boats, balcony, foreground framers
CL=WD+'/clean/'
# boat riders (upper bodies, layer boat)
put('lwtl_rider_camera_woman',load(CL+'lr_02_boat.png'),2195,1262,kind='rider',layer='boat',hpx=62,shadow=False)
put('lwtl_rider_pointing_man',load(CL+'lr_00_boat.png'),2160,1300,kind='rider',layer='boat',hpx=66,shadow=False)
put('lwtl_rider_couple',load(CL+'lr_04_boat.png'),1955,1530,kind='rider',layer='boat',hpx=64,shadow=False)
put('lwtl_rider_boy',load(CL+'lr_05_boat.png'),1900,1572,kind='rider',layer='boat',hpx=58,shadow=False)
put('lwtl_rider_pointing_man',load(CL+'lr_00_boat.png'),1755,1648,kind='rider',layer='boat',hpx=66,shadow=False,flip=True)
# balcony / concourse inside The Land
for nm,x,y,fl in [('lr_06',520,712,False),('lr_03',640,706,False),('lr_10',760,700,False),('lr_01',880,694,True),('lr_09',990,690,False),('lr_02',1090,688,False)]:
    put('balcony_'+nm,load(S+nm+'.png'),x,y,kind='balcony',layer='balcony',hpx=74,shadow=False,flip=fl)
# foreground framing row
fg=[('fgc_00',170,300),('fgc_02',560,320),('fgc_04',1000,330),('fgc_05',1430,340),('fgc_06',1860,320),('fgc_07',2300,330),('fgc_09',2760,330),('fgc_10',3200,340),('fgc_01',3640,320)]
for nm,x,hh in fg:
    put('fg_'+nm,load(S+nm+'.png'),x,2160+int(hh*0.12),kind='foreground',layer='fg',hpx=hh,shadow=False)

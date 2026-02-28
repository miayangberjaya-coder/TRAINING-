



# colors = [
#     "red", 'blue', "green", "purple", "orange", 
#     "darkred", "lightred", "beige", "darkblue", "darkgreen", 
#     "cadetblue", "darkpurple", "white", "pink", "lightblue", 
#     "lightgreen", "gray", "black", "lightgray"
#     ]





        # st.text(
        # "Permasalahan TSP (Traveling Salesman Problem) adalah permasalahan " \
        # "dimana seorang salesman harus mengunjungi semua kota dimana tiap " \
        # "kota hanya dikunjungi sekali, dan dia harus mulai dari dan kembali " \
        # "ke kota asal. Tujuannya adalah menentukan rute dengan jarak total " \
        # "atau biaya yang paling minimum. "
        # )





# def hitung_tsp_cached(marker, nama_kota=None):
#     return tsp(data_kota=marker, nama_kota=nama_kota)

# def buat_map(lokasi):
#     map = folium.Map(
#         location=lokasi,
#         zoom_start= 14
#     )
#     return map

# def tambah_marker(index, map, nama_kota=None):
#     for i, j in enumerate(st.session_state.marker, start= index):
#         folium.Marker(
#             location= j,
#             tooltip= folium.Tooltip(f"Kota-{i}" if nama_kota is None else nama_kota[i], permanent=False, direction="bottom", sticky= False),
#             icon=folium.Icon(color=colors[i], icon="city", prefix= "fa")

#         ).add_to(map)  






# if st.session_state.step == 2:
#     c4 = st.container(border=True)
#     with c4:
#         st.title("Pilih Titik Kota Pada Map")
#         st.divider()
       




# -7.983908,112.6280556






# if st.session_state.step == 3:
#     c5 = st.container(border=True)
#     with c5:
#         st.title("File Excel Data Koordinat Kota")
#         st.divider()






# if st.session_state.step == 4:
#     c6 = st.container(border=True)
#     with c6:
#         st.title("Hasil TSP")
#         st.divider()

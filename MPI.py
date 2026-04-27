try:
    from mpi4py import MPI

    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    data = None

    if rank == 0:
        data = [10, 20, 30, 40]
        print("Process 0 memiliki data awal:", data)

    data = comm.bcast(data, root=0)

    nilai = data[rank % len(data)]
    hasil = nilai * 2

    print(f"Process {rank} menerima nilai {nilai} dan mengolah menjadi {hasil}")

    semua_hasil = comm.gather(hasil, root=0)

    if rank == 0:
        print("Hasil seluruh process:", semua_hasil)
        print("Total hasil:", sum(semua_hasil))

except:
    print("MPI tidak terdeteksi, menjalankan mode simulasi...\n")

    data = [10, 20, 30, 40]
    hasil_semua = []

    print("Process 0 memiliki data awal:", data)

    for rank in range(4):
        nilai = data[rank]
        hasil = nilai * 2

        print(f"Process {rank} menerima nilai {nilai} dan mengolah menjadi {hasil}")

        hasil_semua.append(hasil)

    print("Hasil seluruh process:", hasil_semua)
    print("Total hasil:", sum(hasil_semua))
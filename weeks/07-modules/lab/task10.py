from datetime import date

start = date(int(input("Start year: ")), int(input("Start month: ")), int(input("Start day: ")))
end = date(int(input("End year: ")), int(input("End month: ")), int(input("End day: ")))
days = (end - start).days
print("Days:", days)
print("Full weeks:", days // 7)

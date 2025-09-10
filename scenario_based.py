

def clean(day):
    for i in day:
        i = i.lower()
    day = list(set(day))
    return day


def unique(day1,day2,day3):
    uni = list( (set(day1)  ^ set(day2)) ^ set(day3))
    print(uni)

def inters(day1,day2,day3):
    inte = list( (set(day1)  & set(day2)) & set(day3))
    print(inte)
def exact_one_day(day1,day2,day3):
    inte = list((set(day1) ^ set(day2)) ^ set(day3))
    print(inte)
def pairwise_overlap(day1,day2,day3):
    ans = list((set(day1) & set(day2)) | (set(day2) & set(day3)) | (set(day3) & set(day1)))
    print(len(ans))
def final_report(d1,d2,d3):
    print("unique attendees",unique(day1,day2,day3))
    print("attended all three days ",inters(d1,d2,d3))
    print("attended exactly one day  ",exact_one_day(d1,d2,d3))
    print("pairwise count ",pairwise_overlap(d1,d2,d3))
    
    

day1 =["leena@gmail.com","sangeeta@gmail.com","meera@gmail.com","meera@gmail.com"]
day2 =["leena@gmail.com","radha@gmail.com","meera@gmail.com","sree@gmail.com"]
day3 =["sneha@gmail.com","radha@gmail.com","leela@gmail.com","sree@gmail.com"]


d1 = clean(day1)
d2 = clean(day2)
d3 = clean(day3)
print(d1)
print(d2)
print(d3)
unique(d1,d2,d3)
inters(d1,d2,d3)
exact_one_day(d1,d2,d3)
pairwise_overlap(d1,d2,d3)
final_report(d1,d2,d3)
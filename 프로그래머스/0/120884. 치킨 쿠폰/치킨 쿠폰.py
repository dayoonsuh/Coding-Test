def solution(chicken):
    service_chicken = chicken // 10
    remaining_coupon = (chicken % 10) + service_chicken

    while remaining_coupon // 10 > 0 :
        service_chicken += remaining_coupon // 10
        remaining_coupon = (remaining_coupon % 10) + remaining_coupon // 10

    
    return service_chicken
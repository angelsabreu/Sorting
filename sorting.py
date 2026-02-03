# Student Heights
# A teacher has a list of student heights in centimeters:
# [150, 162, 155, 148, 170]
# She wants to arrange them in ascending order using bubble sort.
# Show the array after each pass of bubble sort.
# How many swaps are made in total?

# def bubble_sort(arr):
#     n = len(arr)
#     total_swaps = 0

#     for i in range(n):
#         swaps_in_pass = 0
#         for j in range(0, n - i - 1):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#                 swaps_in_pass += 1
#                 total_swaps += 1
#         print(f"Pass {i + 1}: {arr}")
#         if swaps_in_pass == 0:
#             break
#     print(f"Total Swaps: {total_swaps}")

# heights = [150, 162, 155, 148, 170]
# bubble_sort(heights)

# Delivery Times
# A delivery company records delivery times (in minutes):
# [35, 20, 45, 25, 30]
# They apply bubble sort to optimize reports.
# How many comparisons are made in total?
# Is bubble sort efficient for this dataset? Explain why.

# def bubble_sort(arr):
#     n = len(arr)
#     total_swaps = 0
#     total_comparisons = 0

#     for i in range(n):
#         swapped = False
#         for j in range(0, n - i -1):
#             total_comparisons += 1
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#                 total_swaps += 1
#                 swapped = True
#             if not swapped:
#                 break
#         return arr, total_comparisons, total_swaps

# delivery_times = [35, 20, 45, 25, 30]
# sorted_list, comps, swaps = bubble_sort(delivery_times)

# print(f"Sorted List: {sorted_list}")
# print(f"Total Comparisons: {comps}")
# print(f"Total Swaps: {swaps}")

def insertion_sort(delivery_times):
    comparisons = 0

    for i in range(1, len(delivery_times)):
        key = delivery_times[i]
        j = i - 1

        while j >= 0:
            comparisons += 1
            if delivery_times[j] > key:
                delivery_times[j + 1] = delivery_times[j]
                j -= 1
            else:
                break
        delivery_times[j + 1] = key
    return delivery_times, comparisons

times = [35, 20, 45, 25, 30]

sorted_times, total_comps = insertion_sort(times)

print(f"Sorted Delivery Times: {sorted_times}")
print(f"Total Comparisons Made: {total_comps}")
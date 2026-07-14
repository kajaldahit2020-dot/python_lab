#1.Store list as ["book", "book", "pen", "pen", "pen", "pencil", "marker", "notebook"]
# 2.Save unique items sold in stationary shop in a set as unq_items_set and display the result
# 3.Find and display total number of unique items sold in stationary shop
# 4.Add sticky_notes to unq_items_set set and display updated set
# 5.Remove pen from unq_items_set set and display updated set
# 6.Check if stapler is present in unq_items_set set and display result
# 7.Remove eraser from unq_items_set and display result. Shouldn't give error if not present
# 8.Assign new_items as ["highlighter", "chart_paper"]. Add all items from new_items to unq_items_set and display updated set
# 1
items_list = ["book", "book", "pen", "pen", "pen", "pencil", "marker", "notebook"]

# 2
unq_items_set = set(items_list)
print(unq_items_set)

# 3
print(len(unq_items_set))

# 4
unq_items_set.add("sticky_notes")
print( unq_items_set)

# 5
unq_items_set.remove("pen")
print(unq_items_set)

# 6
print(f"is stapler is present:",'stapler' in items_list)

# 7
unq_items_set.discard("eraser")
print(unq_items_set)

# 8
new_items = ["highlighter", "chart_paper"]
unq_items_set.update(new_items)
print(unq_items_set)

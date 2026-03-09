class Storage:
    def __init(self, location, shelves, boxes_per_shelf):
        self.location = location
        self.shelves = shelves
        self.boxes_per_shelf = boxes_per_shelf
        self.total_boxes = shelves * boxes_per_shelf
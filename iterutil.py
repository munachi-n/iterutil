class IterUtil:
    @staticmethod
    def chunk(items, size):
        for i in range(0, len(items), size):
            yield items[i:i + size]
    
    @staticmethod
    def flatten(nested):
        result = []
        for item in nested:
            if isinstance(item, list):
                result.extend(IterUtil.flatten(item))
            else:
                result.append(item)
        return result
    
    @staticmethod
    def unique(items):
        seen = set()
        result = []
        for item in items:
            if item not in seen:
                seen.add(item)
                result.append(item)
        return result
    
    @staticmethod
    def group_by(items, key_func):
        result = {}
        for item in items:
            key = key_func(item)
            if key not in result:
                result[key] = []
            result[key].append(item)
        return result
    
    @staticmethod
    def partition(items, predicate):
        true_items = []
        false_items = []
        for item in items:
            if predicate(item):
                true_items.append(item)
            else:
                false_items.append(item)
        return true_items, false_items
    
    @staticmethod
    def reduce(items, func, initial=None):
        it = iter(items)
        if initial is None:
            result = next(it)
        else:
            result = initial
        for item in it:
            result = func(result, item)
        return result

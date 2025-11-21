from itemadapter import ItemAdapter
import json

class CleanDataPipeline:
    def process_item(self, item, spider):
        adapter = ItemAdapter(item)

        title = adapter.get('title')
        if title:
            adapter['title'] = title.strip()
            
        best_picture = adapter.get('best_picture')
        if best_picture is None:
             adapter['best_picture'] = False  # si c'est nan on met false

        return item
    
class JsonWriterPipeline:
    def open_spider(self, spider):
        self.file = open('films.json', 'w', encoding='utf-8')

    def process_item(self, item, spider):
        line = json.dumps(ItemAdapter(item).asdict(), ensure_ascii=False) + "\n"
        self.file.write(line)
        return item
        
    def close_spider(self, spider):
        self.file.close()
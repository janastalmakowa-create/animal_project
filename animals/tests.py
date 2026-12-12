from django.test import SimpleTestCase


class SearchTests(SimpleTestCase):
    def test_search(self):
        # адрес, запрос, число найденных строк
        cases = [
            ('/mammals/', '', 3),
            ('/mammals/', 'ЛЕВ', 1),
            ('/mammals/', 'ТУНДРА', 1),
            ('/birds/', '', 3),
            ('/birds/', 'ОРЁЛ', 1),
            ('/birds/', '80', 1),
            ('/paintings/', '', 3),
            ('/paintings/', 'СОКОЛОВ', 1),
            ('/paintings/', '2018', 1),
            ('/paintings/', 'РЕАЛИЗМ', 1),
            ('/paintings/', 'Летний', 1),
            ('/sculptures/', '', 3),
            ('/sculptures/', 'МРАМОР', 1),
            ('/sculptures/', '120', 1),
            ('/sculptures/', 'Лошадь', 1),
            ('/exhibits/', '', 6),
            ('/exhibits/', 'картина', 3),
            ('/exhibits/', 'БРОНЗА', 1),
            ('/exhibits/', 'несуществующий', 0),
        ]
        for path, query, count in cases:
            response = self.client.get(path, {'search': query})
            self.assertEqual(response.status_code, 200)
            html = response.content.decode()
            # непустая таблица имеет еще строку заголовков
            expected = count + 1 if count else 0
            self.assertEqual(html.count('<tr>'), expected)
            self.assertEqual('Нет результатов' in html, count == 0)

function createForm() {
  // Створюємо нову Google Форму
  var form = FormApp.create('Форма збору даних');

  // Додаємо поле для введення імені
  form.addTextItem()
      .setTitle('Ім’я')
      .setRequired(true);

  // Додаємо поле для вибору дати
  form.addDateItem()
      .setTitle('Дата')
      .setRequired(true);

  // Додаємо список відділів
  form.addListItem()
      .setTitle('Відділ')
      .setChoiceValues([
        'Відділ аналітики',
        'Відділ ІТ',
        'Відділ логістики',
        'Інший'
      ])
      .setRequired(true);

  // Виводимо посилання на форму в лог
  Logger.log('Посилання на форму: ' + form.getEditUrl());
  Logger.log('Посилання для заповнення: ' + form.getPublishedUrl());
}

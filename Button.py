class Button:
  def __init__(self, pos, text_input, image, baseCol, hoverCol, font):
    self.image = image
    self.font = font
    self.x_pos = pos[0]
    self.y_pos = pos[1]
    self.text_input = text_input
    self.baseCol = baseCol
    self.hoverCol = hoverCol

    self.text = self.font.render(self.text_input, True, self.baseCol)

    if image is None:
      self.image = self.text

    self.rect = self.image.get_rect(center=(self.x_pos, self.y_pos))
    self.text_rect = self.text.get_rect(center=(self.x_pos, self.y_pos))

  def update(self, screen):
      screen.blit(self.image, self.rect)
      screen.blit(self.text, self.text_rect)

  def check_for_input(self, position):
      return self.rect.collidepoint(position)

  def change_for_input (self, position):
      if self.rect.collidepoint(position):
        self.text = self.font.render(self.text_input, True, self.hoverCol)
      else:
        self.text = self.font.render(self.text_input, True, self.baseCol)

      self.text_rect = self.text.get_rect(center=(self.x_pos, self.y_pos))

"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.card import *
from tests.commons.commonElementTests_s import *

class Test_card_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the Card

            heritage:
                CommonElementTests_s
    """

    coreClass = Card
    values = {"cardTitle": "Light", "cardLightColor": "accent"}

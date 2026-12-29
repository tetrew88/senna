"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.card import *
from tests.commons.commonElementTests_f import *

class Test_card_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the Card

            heritage:
                CommonElementTests_f
    """

    coreClass = Card
    values = {"cardTitle": "Light", "cardLightColor": "accent"}

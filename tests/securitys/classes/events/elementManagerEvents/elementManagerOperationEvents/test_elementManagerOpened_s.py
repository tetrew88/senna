"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerOperationEvents.elementManagerOpened import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerOpened_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerOpened

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerOpened
    target = ElementManagerTarget()
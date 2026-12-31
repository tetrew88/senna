"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerOperationEvents.elementManagerOpened import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerOpened_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerOpened

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerOpened
    target = ElementManagerTarget()
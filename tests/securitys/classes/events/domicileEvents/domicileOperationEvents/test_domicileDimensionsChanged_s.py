"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileDimensionsChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileDimensionsChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileDimensionsChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileDimensionsChanged
    target = DomicileTarget()
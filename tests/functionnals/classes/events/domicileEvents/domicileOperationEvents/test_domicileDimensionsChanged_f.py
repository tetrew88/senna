"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileDimensionsChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileDimensionsChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileDimensionsChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileDimensionsChanged
    target = DomicileTarget()
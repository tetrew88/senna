"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_busNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusNotConform
    target = BusTarget()

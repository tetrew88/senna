"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_busAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusAttributeNotConform
    target = BusTarget()

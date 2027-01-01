"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_busAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusAttributeNotConform
    target = BusTarget()

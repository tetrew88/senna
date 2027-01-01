"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_busNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusNotConform
    target = BusTarget()

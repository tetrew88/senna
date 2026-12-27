"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processAccessEvents.processInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_processInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessInspected
    target = ProcessTarget()

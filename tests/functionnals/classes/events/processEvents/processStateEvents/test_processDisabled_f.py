"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_processDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessDisabled
    target = ProcessTarget()

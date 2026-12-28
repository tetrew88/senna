"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessLocked
    target = SennaProcessTarget()

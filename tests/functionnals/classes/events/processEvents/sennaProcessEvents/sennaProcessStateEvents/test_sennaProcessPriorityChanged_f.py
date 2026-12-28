"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessPriorityChanged
    target = SennaProcessTarget()

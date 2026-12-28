"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessStateChanged
    target = SennaProcessTarget()

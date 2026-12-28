"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessAccessEvents.sennaProcessInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessInspected
    target = SennaProcessTarget()

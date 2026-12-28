"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessStarted
    target = SennaProcessTarget()

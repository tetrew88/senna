"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessStopped
    target = SennaProcessTarget()

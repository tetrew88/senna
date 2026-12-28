"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessSuspended import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessSuspended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessSuspended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessSuspended
    target = SennaProcessTarget()

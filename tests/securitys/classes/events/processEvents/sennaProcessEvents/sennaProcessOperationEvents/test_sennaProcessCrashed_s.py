"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessCrashed import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessCrashed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessCrashed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessCrashed
    target = SennaProcessTarget()

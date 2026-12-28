"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessKilled import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessKilled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessKilled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessKilled
    target = ExternalProcessTarget()

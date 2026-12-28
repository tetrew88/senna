"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessLocked
    target = ExternalProcessTarget()

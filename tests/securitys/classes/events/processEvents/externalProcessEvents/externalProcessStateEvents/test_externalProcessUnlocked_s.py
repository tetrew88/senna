"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessUnlocked
    target = ExternalProcessTarget()

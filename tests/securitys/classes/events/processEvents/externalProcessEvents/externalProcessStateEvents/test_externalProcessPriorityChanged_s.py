"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessPriorityChanged
    target = ExternalProcessTarget()

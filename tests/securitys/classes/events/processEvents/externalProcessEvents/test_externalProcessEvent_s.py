"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessEvent
    target = ExternalProcessTarget()

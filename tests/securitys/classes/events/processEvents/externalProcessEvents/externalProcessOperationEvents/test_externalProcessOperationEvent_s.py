"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessOperationEvent
    target = ExternalProcessTarget()

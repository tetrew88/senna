"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessStorageEvent
    target = ExternalProcessTarget()

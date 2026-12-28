"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessStorageEvent
    target = ExternalProcessTarget()

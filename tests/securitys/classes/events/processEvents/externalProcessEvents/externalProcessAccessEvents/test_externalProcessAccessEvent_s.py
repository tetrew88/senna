"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessAccessEvents.externalProcessAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessAccessEvent
    target = ExternalProcessTarget()

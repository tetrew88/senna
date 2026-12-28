"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessStateEvent
    target = ExternalProcessTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessLifeCycleEvent
    target = ExternalProcessTarget()

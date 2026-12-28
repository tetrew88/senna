"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessLifeCycleEvent
    target = ExternalProcessTarget()

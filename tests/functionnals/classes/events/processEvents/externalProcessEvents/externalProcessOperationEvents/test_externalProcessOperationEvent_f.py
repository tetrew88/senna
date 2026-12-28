"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessOperationEvent
    target = ExternalProcessTarget()

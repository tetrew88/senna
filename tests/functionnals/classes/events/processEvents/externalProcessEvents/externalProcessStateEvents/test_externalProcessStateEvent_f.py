"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessStateEvent
    target = ExternalProcessTarget()

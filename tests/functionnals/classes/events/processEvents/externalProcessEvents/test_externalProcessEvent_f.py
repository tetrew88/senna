"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessEvent
    target = ExternalProcessTarget()

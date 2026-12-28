"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessAccessEvents.externalProcessAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessAccessEvent
    target = ExternalProcessTarget()

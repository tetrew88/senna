"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessStateChanged
    target = ExternalProcessTarget()

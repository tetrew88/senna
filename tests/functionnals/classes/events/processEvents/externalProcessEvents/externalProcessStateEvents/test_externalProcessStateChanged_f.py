"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessStateChanged
    target = ExternalProcessTarget()

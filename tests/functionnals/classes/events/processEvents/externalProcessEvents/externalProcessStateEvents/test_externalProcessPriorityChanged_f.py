"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessPriorityChanged
    target = ExternalProcessTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessAccessEvents.externalProcessInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessInspected
    target = ExternalProcessTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessModificationDenied
    target = ExternalProcessTarget()

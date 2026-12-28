"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessSaved
    target = ExternalProcessTarget()

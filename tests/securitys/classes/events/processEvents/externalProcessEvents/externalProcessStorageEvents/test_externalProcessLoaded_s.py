"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessLoaded
    target = ExternalProcessTarget()

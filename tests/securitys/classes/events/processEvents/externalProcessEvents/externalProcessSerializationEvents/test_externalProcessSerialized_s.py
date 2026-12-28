"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessSerializationEvents.externalProcessSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessSerialized
    target = ExternalProcessTarget()

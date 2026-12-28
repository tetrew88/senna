"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessSerializationEvents.externalProcessDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessDeserialized
    target = ExternalProcessTarget()

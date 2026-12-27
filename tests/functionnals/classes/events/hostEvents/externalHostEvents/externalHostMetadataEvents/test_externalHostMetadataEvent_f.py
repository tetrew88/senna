"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostMetadataEvent
    target = ExternalHostTarget()

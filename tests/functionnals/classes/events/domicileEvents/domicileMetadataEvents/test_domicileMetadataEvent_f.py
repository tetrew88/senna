"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMetadataEvent
    target = DomicileTarget()
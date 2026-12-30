"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileSourceNameUpdated
    target = DomicileTarget()
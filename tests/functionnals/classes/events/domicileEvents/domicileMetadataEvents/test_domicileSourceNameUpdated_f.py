"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileSourceNameUpdated
    target = DomicileTarget()
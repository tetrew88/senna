"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessSourceNameUpdated
    target = ExternalProcessTarget()

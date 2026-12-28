"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessDescriptionUpdated
    target = ExternalProcessTarget()
